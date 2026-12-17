import os
import subprocess
import sys
import tempfile


def test_entry_is_a_bounded_jpeg() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "entry.png")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run([sys.executable, "main.py"], check=True, env=env)
        data = open(out, "rb").read()
        assert data[:2] == b"\xff\xd8"  # JPEG magic
        assert 0 < len(data) <= 1_048_576


if __name__ == "__main__":
    test_entry_is_a_bounded_jpeg()
    print("ok")
