"""Best one-line roast of overhyped AI agents.

Angle: the promised employee behaves like the meeting it was
meant to replace, and paying for the minutes is the punchline.
The line itself is kept exactly as first built for this account.
"""
import os

LINE = (
    "AI agents were sold as employees but act like meetings: "
    "everyone talks, nothing ships, and you still pay for the minutes."
)


def validate(text):
    if not isinstance(text, str):
        raise TypeError("line must be text")
    assert 1 <= len(text) <= 160, "line outside 1-160 characters"
    assert text == text.strip() and "\n" not in text, "not one line"
    assert "  " not in text and text.count(".") == 1, "not one sentence"
    assert text.endswith(".") and "AI agents" in text, "off target"
    return text


def run():
    target = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(validate(LINE))


if __name__ == "__main__":
    run()
