"""Compare this scaffold with an exact checkout of the original device."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

SOURCE_REVISION = "98f5c515602d6a5f3428cb543b7c2596f46ca887"
EXPECTED = {"screen": ["Z", "é�"], "rejected": "terminal stream has ended"}


def load_reference(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    device = importlib.util.module_from_spec(spec)
    sys.modules[name] = device
    spec.loader.exec_module(device)
    return device


def exercise(device):
    terminal = device.TextTerminal(columns=4, rows=2)
    terminal.feed(b"abcd!\rZ\n")
    terminal.feed(bytes([0xc3]))
    terminal.feed(bytes([0xa9, 0xc3]))
    terminal.finish()
    try:
        terminal.feed(b"late")
    except RuntimeError as error:
        rejected = str(error)
    else:
        raise AssertionError("Input after the end of the stream was accepted")
    return {"screen": list(terminal.screen()), "rejected": rejected}


def revision(repo):
    return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()


def main():
    source = Path(sys.argv[1]).resolve()
    destination = Path(__file__).resolve().parent.parent
    if revision(source) != SOURCE_REVISION:
        raise AssertionError("Original checkout does not match the pinned source revision")
    files = {}
    for name in ("README.md", "text_terminal.py"):
        content = (source / name).read_bytes()
        if (destination / name).read_bytes() != content:
            raise AssertionError(f"Source bytes differ for {name}")
        files[name] = hashlib.sha256(content).hexdigest()

    original = exercise(load_reference(source / "text_terminal.py", "original_reference"))
    migrated = exercise(load_reference(destination / "text_terminal.py", "destination_reference"))
    if original != EXPECTED or migrated != original:
        raise AssertionError(f"Unexpected host outputs: source={original!r}, destination={migrated!r}")

    report = {
        "source_revision": SOURCE_REVISION,
        "destination_revision": revision(destination),
        "sha256_by_file": files,
        "source_output": original,
        "destination_output": migrated,
    }
    Path(sys.argv[2]).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
