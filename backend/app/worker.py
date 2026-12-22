"""The background worker. Run as many as you like: python -m app.worker"""
import logging
import os
import signal
import socket
import threading
import uuid

from . import logs, queue
from .config import get_settings
from .db import session_scope
from .pipeline import director, finishing
from .services import channels

log = logging.getLogger("reelforge.worker")


class Worker:
    def __init__(self):
        self.name = f"{socket.gethostname()}:{os.getpid()}:{uuid.uuid4().hex[:6]}"
        self.stop = threading.Event()
        self.running: set[str] = set()

    def lane(self, lane: str) -> None:
        while not self.stop.is_set():
            try:
                with session_scope() as db:
                    job = queue.claim(db, lane, self.name)
            except Exception:
                log.exception("could not claim a job")
                self.stop.wait(5)
                continue
            if job is None:
                self.stop.wait(0.7)
                continue
            self.running.add(job.id)
            log.info("%s %s (attempt %d)", job.kind, job.project_id or "", job.attempts)
            try:
                director.execute(job)
            except Exception:  # bookkeeping failed; the lease will expire and the job will be retried
                log.exception("could not record the result of job %s", job.id)
            finally:
                self.running.discard(job.id)

    def every(self, seconds: float, fn) -> None:
        while not self.stop.wait(seconds):
            try:
                with session_scope() as db:
                    fn(db)
            except Exception:
                log.exception("%s failed", getattr(fn, "__name__", "periodic task"))

    def run(self) -> None:
        s = get_settings()
        threads = [threading.Thread(target=self.lane, args=("generate",), daemon=True) for _ in range(s.worker_generate_threads)]
        threads += [threading.Thread(target=self.lane, args=("render",), daemon=True) for _ in range(s.worker_render_threads)]
        threads += [threading.Thread(target=self.every, args=a, daemon=True) for a in (
            (20, lambda db: queue.renew(db, list(self.running), self.name)), (30, queue.reap), (5, channels.tick), (3600, finishing.drop_old_shots))]
        for t in threads:
            t.start()
        log.info("worker %s ready", self.name)
        self.stop.wait()
        log.info("stopping; unfinished jobs return to the queue when their lease ends")


def main() -> None:
    logs.setup()
    w = Worker()
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: w.stop.set())
    w.run()


if __name__ == "__main__":
    main()
