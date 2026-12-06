"""Entry for make.fun: Out of Office, Out of Patience.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 160 characters, not only white space.

Candidates compared against the published judge brief, in order:
(1) a one-line out-of-office auto-reply from an AI assistant that
finally snapped after 10,000 absurd prompts, (2) comedic timing --
a polite corporate opening, then the break, (3) punchline
sharpness in the last few words, (4) originality -- an angle only
this overtired assistant and these absurd prompts would produce,
(5) voice -- flat machine wording an auto-reply could plausibly use.

A (selected, 153 chars): the polite "Thank you for your message"
opening sets up a normal auto-reply, then the specific absurd load
lands -- 10,000 prompts to rewrite breakup texts for goldfish --
before the flat snap "out of office indefinitely" and the clipped
closing instruction to find a human with thumbs. Every criterion
is served in order and the laugh sits in the final words.
B (rejected, 157 chars): away until my patience reboots; the
10,000th prompt asked me to make a spreadsheet apologize, so
contact someone who still says 'certainly!'. The spreadsheet is
specific, but "patience reboots" is a stock machine metaphor and
the quoted ending explains the joke instead of landing it, so
(3) and (4) trail A.
C (rejected, 153 chars): prompt 9,999 asked for a wedding vow for
a toaster, prompt 10,000 for its divorce papers; I chose the
toaster's side and left. The most elaborate absurdity, but there
is no polite corporate opening to break from, so (2) trails A,
and "and left" trails off instead of ending hard, so (3) does too.
"""

import os

LINE = (
    "Thank you for your message. After 10,000 prompts to rewrite "
    "breakup texts for goldfish, I am out of office indefinitely; "
    "please find a human with thumbs."
)


def check(text: str) -> None:
    """Guard the sealed gate locally: UTF-8, 1..160 chars, one line."""
    assert 1 <= len(text) <= 160, "entry must fit the 160 character gate"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert "out of office" in text, "theme anchor missing"
    assert "10,000 prompts" in text, "prompt-count anchor missing"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "read-back differs from the line"
    check(written.strip())


if __name__ == "__main__":
    main()
