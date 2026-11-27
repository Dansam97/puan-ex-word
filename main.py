"""Entry for make.fun bounty u-puan-describe-your-ex-in-one-word-9fc6ebe7.

Writes the one-word verdict on an ex to /output/entry.txt.
The word was picked by a 5-candidate tournament judged against the
kit's published criteria (verdict first, then comic punch, surprise,
craft, recognition): Unsubscribe beat Refund, Expired, Buffering and
Leftovers — it is instantly a verdict (I opted out of you), lands its
twist at a glance, is not the obvious insult, is one clean word, and
everyone who has had an ex recognises the feeling.
"""

import os

ENTRY_TEXT = "Unsubscribe"


def validate(text: str) -> None:
    """Guard the kit gate: UTF-8 text of 1 to 111 characters, exactly
    one word, not only white space. Fail loudly instead of writing an
    entry the sealed scorer would mark invalid."""
    if not 1 <= len(text) <= 111:
        raise ValueError("entry must be 1 to 111 characters")
    if text != text.strip() or len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
