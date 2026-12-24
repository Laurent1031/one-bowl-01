import os

LINE = (
    "Chili-sesame tuna-egg bowl: mash 1 can tuna + 2 boiled eggs with "
    "Greek yogurt, soy, sesame, chili crisp; pile over cucumber & carrot, "
    "top crushed peanuts. No cooking, 4 minutes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
