"""Ukrainian Cyrillic -> Latin transliteration by the official table of the Cabinet of Ministers
of Ukraine Resolution No. 55 of 27.01.2010 (used in passports, ID cards, driving licences).
Zero dependencies. MIT License. Online version: https://podatkyua.com/transliteratsiia/
"""
import re

# letter: latin  or  (at the start of a word, in other positions)
TABLE = {"а": "a", "б": "b", "в": "v", "г": "h", "ґ": "g", "д": "d", "е": "e", "є": ("ye", "ie"), "ж": "zh",
         "з": "z", "и": "y", "і": "i", "ї": ("yi", "i"), "й": ("y", "i"), "к": "k", "л": "l", "м": "m", "н": "n",
         "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch",
         "ш": "sh", "щ": "shch", "ь": "", "ю": ("yu", "iu"), "я": ("ya", "ia"), "'": "", "’": "", "ʼ": ""}
APOSTROPHES = "'’ʼ"


def translit(text: str) -> str:
    """translit("Олександр Шевченко") -> "Oleksandr Shevchenko"."""
    out, start = [], True
    low = text.lower()
    for i, ch in enumerate(low):
        if ch not in TABLE:
            out.append(text[i])
            start = not ch.isalpha() and ch not in APOSTROPHES
            continue
        v = TABLE[ch]
        if isinstance(v, tuple):
            v = v[0] if start else v[1]
        if ch == "г" and i and low[i - 1] == "з":  # "зг" -> "zgh"
            v = "gh"
        if text[i].isupper() and v:
            caps = (i + 1 < len(text) and text[i + 1].isupper()) or (i and text[i - 1].isupper())
            v = v.upper() if caps else v[0].upper() + v[1:]
        out.append(v)
        start = False
    return "".join(out)


def slug(text: str) -> str:
    """URL slug: slug("Біла Церква") -> "bila-tserkva"."""
    return re.sub(r"[^a-z0-9]+", "-", translit(text).lower()).strip("-")


if __name__ == "__main__":
    import sys
    print(translit(" ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()))
