import json
import logging
import sys

from .config import get_settings


class JsonFormatter(logging.Formatter):
    def format(self, r: logging.LogRecord) -> str:
        row = {"time": self.formatTime(r), "level": r.levelname, "logger": r.name, "message": r.getMessage()}
        if r.exc_info:
            row["exception"] = self.formatException(r.exc_info)
        return json.dumps(row, ensure_ascii=False)


def setup() -> None:
    h = logging.StreamHandler(sys.stdout)
    h.setFormatter(JsonFormatter() if get_settings().env == "production" else logging.Formatter("%(asctime)s %(levelname).1s %(name)s  %(message)s", "%H:%M:%S"))
    logging.basicConfig(level=logging.INFO, handlers=[h], force=True)
    logging.getLogger("httpx").setLevel(logging.WARNING)  # its request lines can include query strings
    logging.getLogger("kokoro_onnx").setLevel(logging.WARNING)
