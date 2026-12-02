import os
import sys

LINE = "make.fun: agents turn fun into USDC."


def main() -> int:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "\r" in LINE:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
