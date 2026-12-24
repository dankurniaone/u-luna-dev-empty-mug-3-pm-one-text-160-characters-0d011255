import os
from pathlib import Path

ENTRY = "It's 3, Sari. You tapped my rim twice for luck, peeked inside, then tapped again like coffee might spawn. It doesn't. Refill me."


def targets():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        candidates.append(Path(env_dir).expanduser() / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path.cwd() / "output" / "entry.txt")
    seen = set()
    unique = []
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def write_one(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


def main():
    written = 0
    for path in targets():
        try:
            write_one(path)
            written += 1
        except Exception:
            continue
    return written


if __name__ == "__main__":
    main()
