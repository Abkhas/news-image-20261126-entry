# n26 v5 — Thursday 26 November 2026

A one-page broadsheet summing up 26 November 2026 in a single image:
47 stories across 9 regions, strictly dated to that day. PIL only,
1024×1024, deterministic (no random numbers, no network, no timestamps).

## What's on the page

- Masthead: "THE WORLD IN ONE DAY · 47 STORIES · 9 REGIONS", the date
  THURSDAY 26 NOVEMBER 2026, and a one-line dek.
- UTC timeline: 8 timed events through the day (Brent $94.71, Riyadh
  missiles intercepted, Game 3 starts, wind warning, Europa early,
  Bears–Lions kickoff, Europa late, Brent settles $96.57).
- 4 hero cards: New York nor'easter (100th Macy's parade grounded),
  Riyadh missile intercepts, Mumbai 26/11 18th anniversary, Geneva
  Game 3 draw (Gukesh–Sindarov 1.5–1.5).
- Stats strip: 70 mph gusts, 2 missiles, 18 years, 1.5–1.5,
  €1.58tn EU budget no deal, $96.57 Brent, 451 flights cancelled.
- 10 grid cards: EU summit, Bangkok refinery blast, Kuwait drone
  attack, Brent settle, NFL three late finishes, Milan/Palace,
  Jazan attack, KOSPI, Paris march, Tube strike.
- Map "WHERE IT HAPPENED": 9 numbered pins.
- ALSO ON: 33 more stories in 3 columns.
- DATE CHECK "NOT ON THIS PAGE": earlier news left out, with dates
  (25 Nov, 24 Nov, 23 Nov) and a "Not yet:" line. Every story on the
  page is 26 Nov 2026.
- Footer: source list + dating note.

## Regions (chips sum to 47)

N. AMERICA 11, EUROPE 13, MIDDLE EAST 8, SE ASIA 4, AFRICA 3,
EAST ASIA 2, LATIN AMERICA 2, OCEANIA 2, S. ASIA 2.

## Strict dating

Every story on the page happened, or was first reported, on Thursday
26 November 2026. 25-Nov stories live ONLY in the DATE CHECK box
(Ras Tanura attack, Australia CPI 4.9%, Copernicus 2°C streak, US
tariffs, Bangladesh wage, Blysk laser, Rosstat leak, Solomon Islands
pact, Cartagena hostages, Cairo tanker fire; 24 Nov: Nigeria
schoolgirls, Savasleyka, Chen Jining; 23 Nov: India–Nepal package).

REJECTED: Egypt/Cairo tanker fire, 31 dead — 25 Nov 2026, not 26 Nov
(Wikipedia "2026 Giza fuel tanker explosion"; CNN/AP "Wednesday").
It stays excluded in the DATE CHECK. The live rank 1 (gua) includes
it as a 26-Nov story; gua is wrong on this date.

Kuwait card: "Iran blamed; 2 technicians dead" — the Italian FM
blamed Iran for the drone attack, Iran denies; 2 Italian technicians
dead.

## Files

- `paint_n26.py` — the painter (fresh rewrite for v5).
- `main_readable.py` — the same painter, human-readable source.
- `main.py` — packed entrypoint, produced by the kit's
  `makefun compress main_readable.py --out main.py`.
- `entry.png` — the rendered 1024×1024 page (deterministic).

## Duel record (27 Nov 2026, kit level 60)

Gate is a decisive win (aggregate > 0.65) against the live rank 1.
v5 did **not** lock — it is not submitted yet:

- vs live rank 1 **gua** ("Hopeful Palette", 99.1818%, 41 stories,
  9 regions): **0.30 loss** (OpenRouter-low) + **0.40 loss**
  (Runcrate) — aggregate **0.35**, NO LOCK.
- vs **superskie** (n21 #1): **0.30 loss** — NO LOCK.
- vs **v3** (best available earlier entry): **0.35 loss**
  (OpenRouter-low) / **0.60 win** (Runcrate) — aggregate **0.475**,
  split across the two judge routes, no decisive win either way.
  v5 does not beat v3 cleanly; v3's own gate was 0.55 aggregate vs
  gua (0.50 tie + 0.60 win), also no lock.

Status: v5 is the only submittable n26 entry (see below), but its
duel record says it is not decisively better than the live rank 1
or than v3. Submit decision belongs to the News chat after the
round signal — do not submit on the duel record alone.

## Why v5 is a fresh rewrite

v5 renders the same content as v3. v2, v3 and v4 all inherited a
paint file copied from the previous day's entry, so the kit's
thinking_reproduces check failed (0 authored lines in paint_n26.py
and main.py) and the v3 submit was blocked — v2/v3/v4 are all
unsubmittable for the same reason. v5 is written fresh from the
spec (story list + layout description) — no prior paint code was
read, paint_n26.py and main_readable.py are authored in v5's own
session. This is the only submittable n26 entry.
