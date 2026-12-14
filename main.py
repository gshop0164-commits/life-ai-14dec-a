import os

LINE = "My AI assistant knows my calendar, passwords, and excuses — it's the only coworker I apologise to when I'm late."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
