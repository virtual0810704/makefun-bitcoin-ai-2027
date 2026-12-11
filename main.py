import os

LINE = (
    "By end-2027, I'd bet under 1 in 10 AI-agent payments settle in "
    "Bitcoin: agents need instant cents, so they'll spend stablecoins "
    "and keep BTC, if at all, as savings."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
