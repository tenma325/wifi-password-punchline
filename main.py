"""A router that gaslights every guest, politely and forever.

Written for the make.fun bounty Wi-Fi Password Punchline
Sprint, this program holds a single joke built around the
oldest trick in the home-network book: setting the actual
password to the word 'incorrect'. The humour lives in the
error message doing double duty, because the router is not
rejecting the guest at all — it is confirming the password
while sounding like a rejection. Every visitor therefore
apologises for a mistake they never made, retypes the same
word more carefully, and never once suspects the host, who
set the trap months ago and now just smiles and shrugs.
"""

from pathlib import Path

ENTRY = "I set our Wi-Fi password to 'incorrect' so the router does my parenting: every guest types it, gets told 'your password is incorrect,' and apologises to the router instead of asking me."


def password_trap_is_armed(text: str) -> bool:
    """Confirm the joke's password really is the word incorrect.

    The whole punchline collapses if the password were any
    ordinary string, so this helper checks that the entry
    names the trap explicitly: the password is set to the
    word 'incorrect', quoted, before the router speaks.
    """
    return "password to 'incorrect'" in text


def router_line_is_quoted_verbatim(text: str) -> bool:
    """Confirm the router's error message appears word for word.

    Guests only blame themselves because the sentence they
    read is exactly the familiar rejection, so this helper
    requires the quoted phrase 'your password is incorrect'
    to appear intact inside the entry, punctuation included.
    """
    return "'your password is incorrect,'" in text


def guest_apologises_not_host(text: str) -> bool:
    """Confirm the blame lands on the guest, never on the host.

    The closing turn is that the visitor apologises to the
    router itself rather than asking the host for help, so
    this helper requires that apology clause to be the very
    last thing the line says, after the router has spoken.
    """
    return text.rstrip().endswith("instead of asking me.")


def sticky_note_is_avoided(text: str) -> bool:
    """Confirm no sticky-note password appears anywhere in the joke.

    Half the comedy of Wi-Fi passwords is the yellow note
    stuck under the router, and this entry deliberately
    skips that prop: the trap here is the error message
    itself, so this helper insists the note never shows up
    and the router's own words carry the whole punchline.
    """
    return "sticky" not in text.lower() and "note under" not in text.lower()


def punchline_fits_one_line(text: str) -> bool:
    """Check the joke stays a single compact line of comedy.

    The sprint asks for one tight line a friend would repeat,
    so the helper rejects line breaks, demands a closing
    full stop, and keeps the whole joke short enough to be
    retold across a room without anyone losing the thread.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 220


def main() -> None:
    assert password_trap_is_armed(ENTRY), "the password must literally be 'incorrect'"
    assert router_line_is_quoted_verbatim(ENTRY), "the router's rejection must be quoted intact"
    assert guest_apologises_not_host(ENTRY), "the guest must apologise instead of asking the host"
    assert sticky_note_is_avoided(ENTRY), "the router's words, not a sticky note, carry this joke"
    assert punchline_fits_one_line(ENTRY), "one line, compact, ending in a full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
