import os

# Dad text: caps lock, car advice, and a signed sign-off in one reply.
LINE = "OK THANKS. ALSO CHECK YOUR OIL. YOUR MOTHER SAYS CALL HER. I AM NOT YELLING THE CAPS LOCK IS STUCK AGAIN. - DAD"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
