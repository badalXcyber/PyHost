"""Mathematical bold Unicode font helper.

Telegram's Markdown/HTML `*bold*` only renders bold when the client
supports parse_mode — and it breaks if the text itself contains `*`,
`_`, `` ` `` etc. (you have to escape them). Mathematical Bold Unicode
characters, on the other hand, are just normal Unicode code points —
they render "bold" on every device, in captions, in usernames, in
buttons, even with no parse_mode at all, and never need escaping.

Usage:
    from utils.fonts import bold

    text = bold("PyHost — Cloud Panel")
    # -> "𝐏𝐲𝐇𝐨𝐬𝐭 — 𝐂𝐥𝐨𝐮𝐝 𝐏𝐚𝐧𝐞𝐥"
"""
from __future__ import annotations

BOLD_MAP = {
    'A': '𝐀', 'B': '𝐁', 'C': '𝐂', 'D': '𝐃', 'E': '𝐄', 'F': '𝐅', 'G': '𝐆', 'H': '𝐇', 'I': '𝐈', 'J': '𝐉',
    'K': '𝐊', 'L': '𝐋', 'M': '𝐌', 'N': '𝐍', 'O': '𝐎', 'P': '𝐏', 'Q': '𝐐', 'R': '𝐑', 'S': '𝐒', 'T': '𝐓',
    'U': '𝐔', 'V': '𝐕', 'W': '𝐖', 'X': '𝐗', 'Y': '𝐘', 'Z': '𝐙',
    'a': '𝐚', 'b': '𝐛', 'c': '𝐜', 'd': '𝐝', 'e': '𝐞', 'f': '𝐟', 'g': '𝐠', 'h': '𝐡', 'i': '𝐢', 'j': '𝐣',
    'k': '𝐤', 'l': '𝐥', 'm': '𝐦', 'n': '𝐧', 'o': '𝐨', 'p': '𝐩', 'q': '𝐪', 'r': '𝐫', 's': '𝐬', 't': '𝐭',
    'u': '𝐮', 'v': '𝐯', 'w': '𝐰', 'x': '𝐱', 'y': '𝐲', 'z': '𝐳',
    # bold digits — handy for stats/dashboard numbers (RAM, CPU, counts, etc.)
    '0': '𝟎', '1': '𝟏', '2': '𝟐', '3': '𝟑', '4': '𝟒',
    '5': '𝟓', '6': '𝟔', '7': '𝟕', '8': '𝟖', '9': '𝟗',
}


def bold(text: str) -> str:
    """Convert plain ASCII letters/digits in `text` to Mathematical Bold Unicode.

    Anything not in BOLD_MAP (spaces, emoji, punctuation, non-ASCII text,
    other Unicode) passes through untouched — safe to call on any string,
    including ones that already contain emoji or symbols.
    """
    return "".join(BOLD_MAP.get(ch, ch) for ch in text)
