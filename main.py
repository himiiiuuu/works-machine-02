import os

LINE = (
    "My README just says 'works on my machine' because the honest version "
    "was a setup guide reading: keep my Desktop folder named do_not_delete, "
    "never restart anything, and pretend that .env file committed itself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
