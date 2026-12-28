# Sermon Register

Find a Lars Levi Laestadius sermon by church day, Bible text, or book and number, and see
its number in every other postilla. 25 editions, 9 languages. Live at
https://lll-register.netlify.app.

The app is two files: no build step, no server, no database.

- `index.html` — the whole app
- `sermons.js` — 476 sermons, generated from the register

Only needed to regenerate the data:

- `source-register-2026-12.xlsx` — the register it was built from
- `build_sermons.py` — reads the spreadsheet, writes `sermons.js`
- `build_calendar_map.py` — register day spellings → calendar days
- `editions_old.json` — details of the 19 editions carried over from the May 2025 build

Source: *Sermon Register - Sortable* spreadsheet, December 2026 (last modified
2026-12-17) — Old Apostolic Lutheran Church. It replaces *Sermon Cross-Reference, English,
May 2025*, which gave 312 sermons in 19 editions.

## Editions, in dropdown order
English first, then Finnish, then Swedish, then the rest.

| Lang | Code | Name in the app | Printed |
|---|---|---|---|
| English | III* | Third Postilla 2025 | 2025 |
| English | III | Third Postilla 1924-2001 | 1924/1936/1967/2001 |
| English | IV | Fourth Postilla | 1985/2008 |
| English | V | Fifth Postilla | 2019 |
| English | NP* (new) | New Postilla 2023/2026 | 2023/2026 |
| English | NP | New Postilla 1925-2001 | 1925/1960/2001 |
| English | H (new) | House Postilla Sermons — by PAGE number | 1894/1939, addition 1986/2002 |
| English | F (new) | The Fathers Voice I-III | 1992/1998/2007 |
| English | LP (new) | The Little Postilla | 2010 |
| Finnish | SI-III | Saarnat I-III | 1998/2000 |
| Finnish | PI-II2 (was PI-II) | Postilla (Panula) | 1964 |
| Finnish | IA (new) | Isän Ääni | no year given |
| Swedish | SW | Postilla (Wettainen) | 1985 |
| Swedish | FR | Fadersrösten | 1960–1989 |
| Swedish | B | Evangeliepostilla (Boreman) | 1957 |
| Swedish | P | Predikningar (Pietiläinen) | 1967 |
| Swedish & Norwegian | PI-II (new) | Postilla (Biblioteca Laestadiana) | 2026 |
| Norwegian | RRS | Prekensamling I-III | 1984/1988/1993 |
| Norwegian | AB | Tredie Postille | 1948/1953 |
| Sámi | PW | Poasttal — by PAGE number | 1988 |
| German | JH | Predigten | 1995 |
| Russian | Sp | Sbornik propovedej | 1999 |
| Russian | Pr | Propovedi | 2010 |
| Latvian | Spr | Sprediķi | 2011 |
| Estonian | Ju | Jutlustekogu | 2014 |

**PI-II changed meaning.** It used to be the Finnish Panula postilla. The new register gives
PI-II to the 2026 Biblioteca Laestadiana postilla and calls Panula PI-II2.

Some of the register's own endnotes still use the old code: N1 ("PI-II 360"), N20 ("129
contained in 122"), N21 ("PI-II 278") and N22 ("PI-II 363") all mean Panula, now PI-II2. They
are shown as the register prints them.

## How the lookup works
The new register is one sortable table with one row per sermon, and every edition,
English ones included, is a column. A lookup reads across the row. No join between tables
is needed, and the build does none: 476 rows, 476 sermons.

The May 2025 register was five tables, one per English postilla, so the old build had to
join rows that shared a reference. That join also merged some different sermons, through
shared `RS (B)` mission-supplement references. Rows it had merged are now separate wherever
the new register lists them separately. For example NP 41 and NP 91 used to be one entry;
they are now two, both carrying endnote E1 "NP 41 same as NP 91".

Reference forms are preserved as printed: `13B` and `3A` are sub-parts, `(B)` beginning
only, `(E)` end only, `(M)` middle, `80:3` is volume 80 sermon 3, `RS`/`SB` are the
one-off mission-supplement printings. The page says these in words: "8, beginning only",
"vol. 71, no. 4", "page 43, sermon 3". Typing a plain number matches all of its
qualified forms, so `73` finds `73 (E)`; typing `13B` finds only 13B. `H` is page then sermon number, `43(3)`; `F` and
`IA` are article then book number, `220(II)`. Leading zeros were stripped from the data
("014" → "14") and are ignored in what you type, so `014` and `14` both work.

A blank cell in the register means no equivalent is listed — the app says so rather
than guessing.

## The page
One screen, rebuilt 2026-12-28. The two tabs, the From/To pickers and the wall of language
buttons are gone.

**The day.** Opens on the **next occasion**, worked out from today's date, not just the next
Sunday: if Good Friday, Ascension Day, Christmas or Epiphany comes first, that is what it
opens on, with its date. The arrows step through the dated days in order. When a feast lands
on a Sunday the arrows stop on both. Tapping the day's name opens the list of all days. A day
with no sermons (Holy Thursday in this register) is never offered.

**Languages.** English, Finnish and Swedish have buttons, with English on to start (Alex,
2026-12-28); More shows the rest. A language that is on keeps its button when More is closed.
Picks are remembered. The postilla printed in Swedish and Norwegian shows under either, so it has no
button of its own. Sermons with nothing in the picked languages are counted in a line at the
bottom ("3 more not in Latvian") instead of shown as empty cards.

**Search**, one box. Results come up as you type, in the same layout: the headline reads
"Results for ..." with a link back to the day you were on. Enough of one day's name to be sure
(`palm`) simply opens that day. Nothing pops up when the box is tapped.
- a day: `Christmas`, `1st after Trinity`
- a Bible text: `Matt 21`, `Matt21`, `matthew 21:9`, `1 John 2`. Chapter and verse are read as
  numbers, so `Matt 2` is chapter 2 and never chapter 21.
- a book and number: `Third Postilla 54`, `panula 33`, or the register's code, `III 54`. The
  line asked for is highlighted.
- a number alone: that number in every book showing.

A register code wins over a Bible book (`Pr 3` is Propovedi, `Prov 3` is Proverbs), and a Bible
book wins over part of a book's name.

**A sermon** is a box, as in the original: Bible text on top, then book and number by language, with no authors or years. The
register's notes sit at the bottom of the box, as the register prints them. Tapping a box does
nothing: Alex took the every-book view out on 2026-12-28, and the language buttons bring in the
other books. With one language on, the box leaves the language's name out. The register's
own wording of the day shows only when it says something the day's name doesn't.

Always dark, in the original dark blue (Alex, 2026-12-28).

## The church calendar
`churchDayId()` implements the historic Nordic Lutheran year the register is written
in — Septuagesima, Sexagesima, Shrove, Mid-Lent, and Sundays after Trinity — not the
post-1969 Roman calendar. Easter comes from the Gregorian computus; Advent 1 is the fourth
Sunday before Christmas. `walk()` steps from today to the first dated occasion, whether it
falls on a Sunday or not: fixed feasts (New Year, Epiphany, Candlemas, Mary's Day,
St John the Baptist, St Michael's, All Saints, Christmas, 2nd Christmas Day), movable
weekday observances (Holy Thursday, Good Friday, 2nd Easter Day, Ascension, 2nd Day of
Pentecost), and otherwise the Sunday. It reads the browser's local date. Rogation and
prayer days are deliberately not computed — they were set by proclamation and guessing
them would be wrong.

Verified against known dates and across 2020-2040: every Sunday maps to a real day in the
list, Advent 1 always lands between 27 Nov and 3 Dec, and each year has exactly one Easter,
Pentecost, Trinity Sunday, Advent 1 and Judgement Sunday.

## Calendar cleanup
The register writes the same day several different ways. `build_calendar_map.py` maps 105
spellings to 91 canonical days, and `build_sermons.py` adds six new ones, for **97 canonical
days**, ordered by the church year (Advent through After Trinity, then feast
days, rogation and prayer days, and non-calendar occasions like Communion and Reading
Examination sermons).

The six new occasions, all under "Other occasions": Catechism Sermon, Communion Sermon for
the Dying, Possibly a Confirmation Sermon, Sermon, Sermon Excerpts, and Day of Mourning for
King Oscar I.

**Second occasions.** Some rows carry another occasion in parentheses, such as "3rd after
Epiphany (2nd Rogation Day)". The sermon is then listed under both days. 75 sermons are
listed under more than one day. Three rows (F 75(I), 91(I) and 123(II)) have no calendar day,
so they turn up only through search or number lookup.

12 merges, including:

| Canonical day | Register spellings folded in |
|---|---|
| Trinity Sunday | Trinity, Holy Trinity, Trinity Day |
| Sunday after New Year | Sunday after New Year, Sunday after New Year's Day, 1st after New Year |
| St John the Baptist Day | St John the Baptist Day, John the Baptist Day |
| St Michael's Day | St Michael's Day, St Michaels Day |
| 3rd Sunday in Advent | 3rd in Advent, 3rd after Advent |
| 2nd after Epiphany | 2nd after Epiphany, 2nd after Ephiphany (typo) |
| Easter Sunday | Easter Sunday, Easter |
| Candlemas | Candlemas, Candlemass |
| Shrove Sunday | Shrove, Shrove Sunday |
| 2nd Christmas Day | 2nd Christmas Day, 2nd Christmas D |
| Sunday after Christmas | Sunday after Christmas, 1st after Christmas |
| 2nd Day of Pentecost | 2nd Pentecost Day, 2nd Day of Pentecost |

**The register's own wording is shown wherever it differs from the day's name**, so if a merge
is wrong you can see it rather than having it hidden. The mapping is explicit, and the build
does not fail on a spelling it doesn't know: it leaves that occasion off and prints it under
"skipped parts". Two are skipped today, "Penultimate Sunday" and "St Bartholomew's Sunday";
the sermons concerned are still listed under their other occasion.

Kept deliberately separate, by Alex's call (2026-08-18): **Mary's Day** and **Day of
Annunciation** are two days, not one. *2nd in Mid-Lent* is likewise its own day rather
than folded into *Mid-Lent Sunday*.

One merge is a judgement call worth knowing: *3rd after Advent* into *3rd in Advent*,
since Advent Sundays are counted "in" and this reads as a slip.

## Regenerating
Needs Python 3 with `openpyxl`.

    python3 build_sermons.py

This reads `source-register-2026-12.xlsx` and overwrites `sermons.js`. For a newer register,
change the file name in the script, run it, and check the "skipped parts" line for day
spellings that need mapping. Edition names, years and counts are set in the script. The
sermon, edition and language counts in the app's footer are worked out from the data; its
source line is text in `index.html`.
