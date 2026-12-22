"""Operator commands: python -m app.cli <command>"""
import argparse
import getpass
import hashlib
import sys

import httpx
from sqlalchemy import delete, select

from .config import get_settings
from .db import session_scope
from .models import AuthSession, User
from .providers.local_voice import MODEL, STYLES
from .security import hash_password

BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
FILES = {
    "kokoro-v1.0.onnx": "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5",
    STYLES: "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}


def setup_voice() -> None:
    """Download the open Kokoro voice model, check it, and expose its phoneme durations for exact captions."""
    import onnx

    d = get_settings().voice_model_dir
    d.mkdir(parents=True, exist_ok=True)
    if (d / MODEL).exists() and (d / STYLES).exists():
        print("Already installed")
        return
    for name, want in FILES.items():
        print(f"Downloading {name}")
        digest, part = hashlib.sha256(), d / f"{name}.part"
        with httpx.stream("GET", f"{BASE}/{name}", follow_redirects=True, timeout=120) as r, part.open("wb") as f:
            r.raise_for_status()
            for chunk in r.iter_bytes(1 << 20):
                digest.update(chunk)
                f.write(chunk)
        if digest.hexdigest() != want:
            part.unlink()
            sys.exit(f"{name} does not match its expected checksum. Nothing was installed.")
        part.replace(d / name)
    m = onnx.load(str(d / "kokoro-v1.0.onnx"))
    m.graph.node.append(onnx.helper.make_node("Cast", ["/encoder/Clip_output_0"], ["duration"], to=onnx.TensorProto.INT64, name="phoneme_durations"))
    m.graph.output.append(onnx.helper.make_tensor_value_info("duration", onnx.TensorProto.INT64, None))
    onnx.save(m, str(d / MODEL))
    (d / "kokoro-v1.0.onnx").unlink()
    print(f"Voice ready in {d}")


def reset_password(email: str) -> None:
    pw = getpass.getpass("New password: ")
    if len(pw) < 10:
        sys.exit("Use at least 10 characters")
    with session_scope() as db:
        user = db.scalar(select(User).where(User.email == email.lower()))
        if user is None:
            sys.exit("No such account")
        user.password_hash = hash_password(pw)
        db.execute(delete(AuthSession).where(AuthSession.user_id == user.id))
    print("Password changed. All sessions were signed out.")


def main() -> None:
    p = argparse.ArgumentParser(prog="python -m app.cli")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("setup-voice", help="install the built-in narrator (about 350 MB)")
    sub.add_parser("reset-password", help="set a new password for an account").add_argument("email")
    a = p.parse_args()
    setup_voice() if a.cmd == "setup-voice" else reset_password(a.email)


if __name__ == "__main__":
    main()
