import os

LINE = "I deleted the production database at 4:58pm. Good news: the restore is scheduled. Bad news: I scheduled it for Monday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
        f.write(LINE)


if __name__ == "__main__":
    main()
