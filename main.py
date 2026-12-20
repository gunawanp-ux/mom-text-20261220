import os

LINE = (
    "HELLO FAMILY this was for your sister only: Dad's pudding is "
    "gone, blame the dog. HOW DO I STOP THE CAPITALS?? Love Mom"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
