import os

LINE = "Hello is hardcoded, World is feature-flagged, the space has an on-call rotation — the other 397 are fear formatted as YAML; v1 printed Goodbye."

assert len(LINE) <= 160, f"LINE is {len(LINE)} chars, limit is 160"
assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
