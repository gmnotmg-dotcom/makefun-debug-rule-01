"""Write the one-sentence debugging rule to /output/entry.txt."""

import os

RULE = "When a step reports success but nothing changed, verify the side effect yourself: re-read the record, list the file, or check the queue before trusting the green check."

def main():
    # Gate self-check: 1-200 chars, not only whitespace, one sentence.
    assert 1 <= len(RULE) <= 200, "rule must be 1-200 characters"
    assert RULE.strip(), "rule must not be only whitespace"
    assert RULE.count(".") == 1 and RULE.endswith("."), "rule must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)

if __name__ == "__main__":
    main()
