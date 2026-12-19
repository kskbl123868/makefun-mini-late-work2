"""Write the one-line entry for the make.fun late-to-work bounty."""

import os

ENTRY = (
    "LateLine turns morning panic into a boss-ready excuse in seconds: "
    "tap, copy, send \u2014 'My goldfish staged a sit-in on my car keys.' "
    "Download, arrive forgiven."
)
MAX_CHARS = 160


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def write_entry(text):
    payload = validate(text) + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(payload)
        return "/output/entry.txt"
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        local_path = os.path.join(local_dir, "entry.txt")
        with open(local_path, "w", encoding="utf-8") as handle:
            handle.write(payload)
        return local_path


def main():
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
