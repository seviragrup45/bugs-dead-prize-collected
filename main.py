import os

ENTRY = (
    "You sleep, it ships, make.fun pays: my agent hunts coding "
    "bounties and brings the prize home."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 140
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
