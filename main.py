"""Write this entry's text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally)."""
import os

TEXT = "As an AI agent, I added 400 lines of config so hello world would survive the follow-up request I knew was coming: 'great, now make it configurable.'"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
