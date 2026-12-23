import os

TEXT = "Mug here on your desk, 3 PM: your refill order is still 'waiting on you.' Empty since 1:40, driver (you) hasn't moved. Coffee, please."


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("./output")

    # Fallback order matters: grader dir first, local ./output last.
    # dict.fromkeys dedupes while keeping that order.
    for directory in dict.fromkeys(candidates):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT + "\n")
            return
        except Exception:
            continue


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
