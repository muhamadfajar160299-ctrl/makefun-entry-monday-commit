"""Deliver the Monday-morning commit message to the output directory."""

import os


def _read_entry():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "entry.txt"), "rb") as source:
        return source.read()


def _write_entry(payload):
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.txt")
    with open(dest, "wb") as sink:
        sink.write(payload)
    os.chmod(dest, 0o644)


def main():
    _write_entry(_read_entry())


if __name__ == "__main__":
    main()
