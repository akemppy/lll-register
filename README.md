# Sermon Cross-Reference

Pick a postilla, type a sermon number, get the matching number in another postilla.
Lars Levi Laestadius sermons, 19 editions, 10 languages.

Two files, no build step, no server, no database.

- `index.html` — the whole app
- `sermons.js` — 312 linked sermons generated from the register
- `source-register-2025-05.docx` — the register it was built from (kept for regeneration)

Source: *Sermon Cross-Reference, English, May 2025* — Old Apostolic Lutheran Church.

## Editions, in dropdown order
English first, then Finnish, then Swedish, then the rest.

| Lang | Codes |
|---|---|
| English | III* (2025), III (1924/1936/1967/2001), IV (1985/2008), V (2019), NP (1925/1960/2001) |
| Finnish | SI-III (Saarnat I–III), PI-II (Panula) |
| Swedish | SW (Wettainen), FR (Fadersrösten), B (Boreman), P (Pietiläinen) |
| Norwegian | RRS, AB |
| Sámi | PW — listed by PAGE number, not sermon number |
| German | JH |
| Russian | Sp, Pr |
| Latvian | Spr |
| Estonian | Ju |

## How the lookup works
The register is five tables, one per English postilla. Each row lists that English
sermon's number alongside every non-English edition — but never alongside another
English edition. So English→English needs a join.

The build groups rows into single sermons by exact shared reference: if two rows both
say `SI-III 132`, they are the same sermon. 425 register rows collapse into 312
sermons. This is what makes III→V work, and it reproduces the register's own endnotes
(E5 "III 64 contained in V 54", E3 "NP 73 second half same as V 35") without those
being coded by hand.

Reference forms are preserved as printed: `13B` and `3A` are sub-parts, `(B)` beginning
only, `(E)` end only, `(M)` middle, `80:3` is volume 80 sermon 3, `RS`/`SB` are the
one-off mission-supplement printings. Typing a plain number matches all of its
qualified forms, so `73` finds `73 (E)`.

A blank cell in the register means no equivalent is listed — the app says so rather
than guessing.

## Two modes

**By calendar day** (first tab, and the default)

Opens on the **next occasion**, worked out from today's date — not just the next Sunday.
If Good Friday, Ascension Day, Christmas or Epiphany comes first, that is what it opens on,
and a small line names it with its date - "next: Good Friday - Fri 3 Apr 2026". Pick any other day from the dropdown, then tap
languages to show.

Cards are deliberately spare: one header line carrying the Bible text and, italicised
beside it, the register's own wording of the day; then book name and number grouped by
language. Nothing else — no authors, years or codes.
Book names alone identify the edition ("Third Postilla 2025" vs "Third Postilla
1924-2001"); no two are the same. Numbers are labelled "no. 12", or "p. 9" for Sámi, which
is indexed by page. A language with no entry is simply left out. Separate cards are always
separate sermons; adding a language adds rows inside a card, never a card.

A search box above the picker matches Bible text, day names and the register's own
wording, ignoring spaces and case — "Matt21" finds "Matt 21:1-9". Results span the whole
register and each card shows which day it belongs to. Clearing the box returns to the day.

Language chips are unlabelled - just the language name, no counts. Language picks and the
last tab used are remembered.

## The church calendar
`churchDayId()` implements the historic Nordic Lutheran year the register is written
in — Septuagesima, Sexagesima, Shrove, Mid-Lent, and Sundays after Trinity — not the
post-1969 Roman calendar. Easter comes from the Gregorian computus; Advent 1 is the fourth
Sunday before Christmas. `nextEvent()` walks forward from today and returns the first dated occasion, whether it
falls on a Sunday or not: fixed feasts (New Year, Epiphany, Candlemas, Mary's Day,
St John the Baptist, St Michael's, All Saints, Christmas, 2nd Christmas Day), movable
weekday observances (Holy Thursday, Good Friday, 2nd Easter Day, Ascension, 2nd Day of
Pentecost), and otherwise the Sunday. It reads the browser's local date. Rogation and
prayer days are deliberately not computed — they were set by proclamation and guessing
them would be wrong.

Verified against known dates and across 2020-2040: every Sunday maps to a real day in the
list, Advent 1 always lands between 27 Nov and 3 Dec, and each year has exactly one Easter,
Pentecost, Trinity Sunday, Advent 1 and Judgement Sunday.

**By sermon number** — pick two editions, type a number, get the match.

## Calendar cleanup
The register writes the same day several different ways. 105 distinct strings collapse to
**91 canonical days**, ordered by the church year (Advent through After Trinity, then feast
days, rogation and prayer days, and non-calendar occasions like Communion and Reading
Examination sermons).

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

**The register's own wording is still shown on every sermon**, so if a merge is wrong you
can see it rather than having it hidden. The mapping is `build_calendar_map.py`; every one
of the 105 strings is mapped explicitly, and the build fails if a new register introduces
one that isn't.

Kept deliberately separate, by Alex's call (2026-08-18): **Mary's Day** and **Day of
Annunciation** are two days, not one. *2nd in Mid-Lent* is likewise its own day rather
than folded into *Mid-Lent Sunday*.

One merge is a judgement call worth knowing: *3rd after Advent* into *3rd in Advent*,
since Advent Sundays are counted "in" and this reads as a slip.

## Regenerating
The extractor lives in the chat transcript that built this. Re-run it against a newer
register .docx to rebuild `sermons.js`. Nothing else changes.
