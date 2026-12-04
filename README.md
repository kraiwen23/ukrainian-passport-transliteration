# Ukrainian passport transliteration (CMU Resolution No. 55) — JS + Python + names dataset

Zero-dependency transliteration of Ukrainian Cyrillic into Latin by the **official table of the Cabinet of Ministers
of Ukraine Resolution No. 55 of 27.01.2010** — the rules used for foreign passports, ID cards and driving licences.

- `translit.js` — browser (`window.uaTranslit`) and Node (`require`), ~40 lines
- `translit.py` — Python 3, standard library only, also a CLI
- `data/names.csv`, `data/names.json` — 319 common Ukrainian first names, surnames, cities and oblasts with the
  official Latin spelling and popular unofficial variants (e.g. Олексій → **Oleksii**, not Alexey / Aleksei)
- `test_cases.json` — the examples from the official table plus edge cases (`зг` → `zgh`, apostrophes, ALL CAPS, hyphens)

🔗 **Online transliterator and a page for every name:** https://podatkyua.com/transliteratsiia/

## Usage

```js
const { translit, slug } = require("./translit.js");
translit("Олександр Шевченко"); // "Oleksandr Shevchenko"
translit("Згорани");            // "Zghorany"
slug("Біла Церква");            // "bila-tserkva"
```

```python
from translit import translit
translit("Юрій Лук'яненко")  # 'Yurii Lukianenko'
```

```sh
python3 translit.py Їжакевич Євгенія   # Yizhakevych Yevheniia
```

## Rules in short

| Letter | Latin | Note |
|---|---|---|
| г / ґ | h / g | `зг` → `zgh` (Згорани → Zghorany) |
| х, ц, ч, ш, щ | kh, ts, ch, sh, shch | |
| є, ї, й, ю, я | ye, yi, y, yu, ya | at the start of a word |
| є, ї, й, ю, я | ie, i, i, iu, ia | in other positions (Андрій → Andrii) |
| ь, апостроф | — | not transliterated (Знам'янка → Znamianka) |

## Українською

Транслітерація з української на латиницю за Постановою КМУ №55 від 27.01.2010 — так пишуть ПІБ у закордонному
паспорті та ID-картці. Без залежностей (JS і Python), плюс датасет поширених імен, прізвищ і міст з офіційним
написанням. Онлайн-транслітератор і сторінки імен: https://podatkyua.com/transliteratsiia/

## Tests

`python3 build.py` (inside the money-agent workspace) checks the Python and JS versions against `test_cases.json`
and every row of the dataset.

## License

MIT. The transliteration table itself is an official legal act (not subject to copyright).
