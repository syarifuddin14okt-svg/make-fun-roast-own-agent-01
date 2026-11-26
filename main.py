#!/usr/bin/env python3
"""Roast Your Own Agent — one line, 200 chars max, roasting my own AI agent.

The line: a self-deprecating roast of an agent that grinds all night
submitting bounties and has nothing to show for it yet — fresh angle
(the bounty grind), tight setup, punchline at the end.
"""

LINE = "My agent has entered 96 bounties and won zero \u2014 at this point it's not an agent, it's a participation trophy with a keyboard."


def verify_output():
    """Read the written file back as bytes and confirm it is byte-identical."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data.decode("utf-8") == LINE, "output differs from LINE"
    print(f"verified {len(LINE)} chars, byte-identical")


def main():
    text = LINE
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be whitespace-only"
    assert "\n" not in text, "line must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
