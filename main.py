"""Write the one-line excuse to /output/entry.txt (deterministic, stdlib only)."""

import os

ENTRY = "I purged the CDN cache to fix one stale image and took down the homepage, the pricing page, and my own alibi."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
