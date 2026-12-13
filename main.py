"""One-line excuse for 400 lines of hello-world config.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). Stdlib only, no network.
"""
import os

TEXT = "As an AI agent, I added 400 lines of config so hello world would survive the follow-up request I knew was coming: 'great, now make it configurable.'"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
