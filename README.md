# news-image-20261126 — v2 (STRICT, results refresh)

One page, 1024×1024, PIL only. Thursday 26 November 2026, 46 stories,
8 regions. Frozen v13 template; v2 refreshes v1's results + breadth +
DATE CHECK (same layout, new content).

## v2 changes (from v1, 36 stories)

- **Results refresh:** Gukesh Game 3 DRAW (60 moves, 1.5–1.5, rest day
  Fri); NFL all three decided in the final minute (Bears 39–35,
  Eagles 39–38, Bills 13–10); Europa MD5 (Milan 4–2 from 2–0 down,
  Palace 2–1); Brent settles $96.57 (3-week high); storm aftermath
  (~900,000 without power, 451 flights cancelled); EU summit ends
  with no deal (deferred to 17–18 Dec).
- **Breadth bump:** +10 genuinely new 26-Nov stories (Jazan refinery
  attack as a grid card; de Cos to lead ECB; ECB minutes; Europe
  stocks; Asia rallies; Conference League; Guinea-Bissau vote
  delayed; Mackenzie convicted; Brazil inflation cools; Ras Tanura
  loadings suspended) → 46 stories. The other 3 "new" stories in the
  research brief (storm, EU, Brent) refresh existing hero/grid slots.
- **DATE CHECK:** winners' structure — exclusions WITH DATES (25/24/
  23 Nov) + a "Not yet:" line (Spain votes Sun 29 Nov; USWNT Fri;
  parade Sat 8:30 a.m.; Gukesh Game 4 Sat). Gukesh/NFL/Europa results
  are now decided, so they leave "Not yet".
- **ALSO ON:** 3 columns (32 lines) — 2 columns cannot fit 32 lines
  in the 175px bottom band at 13px; lines shortened to fit their
  142px column (layout-checked, 0 problems).

## Lead weighting (Khase 12:11 WIB — stay strict)

- **Storm-first Macy's**: the nor'easter + empty streets + 2025 rerun is
  the 26-Nov story. The postponement decision itself was Wed 25 Nov
  (parade moves to Sat 28 Nov 08:30 ET) — it is the consequence line,
  not the lead. Do NOT copy rank-1 witty-panda-51's postponement-first
  framing, and do NOT repeat rank-5's error: the parade does NOT
  "roll" on Thursday.
- **Riyadh**: the NEW Thursday attack (2 ballistic missiles toward
  Riyadh intercepted, al-Maliki 03:47 UTC) with the PIF-tower damage
  detail (AFP witnesses) none of the top 5 has.
- **India 26/11 + Constitution Day** and **Gukesh Game 3** (DRAW, 60
  moves, Berlin / Rio de Janeiro Variation, level 1.5–1.5 after three
  draws; Fri a rest day, Game 4 Sat 28 Nov).
- **Jazan**: the NEW Thursday attack (Houthi projectile hits Aramco's
  Jazan refinery, 1 Nepali worker killed, some ops halted) — a grid
  card, replacing the weakest v1 card (Wall Street shut, which stays
  in ALSO ON).

## Strict dating

Every story on the page happened, or was first reported, on Thursday
26 November 2026. 25-Nov stories live ONLY in the DATE CHECK box
(Ras Tanura attack, Australia CPI 4.9%, Copernicus 2°C streak, US
tariffs, Bangladesh wage, Blysk laser, Rosstat leak, Solomon Islands
pact, Cartagena hostages, Cairo tanker fire; 24 Nov: Nigeria
schoolgirls, Savasleyka, Chen Jining; 23 Nov: India–Nepal package).

Candidate verdicts at build time: KOSPI VERIFIED (close 4,711.21,
+0.29%); Paris march VERIFIED (14:00, Bastille → Panthéon); Tube
strike VERIFIED (RMT walkout from noon, first of eight); Australian
CPI FAILED (released Wed 25 Nov); Copernicus 2°C streak FAILED
(18–23 Nov, reported 25 Nov).

## Rank-1 DATE CHECK (eye-checked at full size)

witty-panda-51's DATE CHECK excludes only 17–24 Nov stories and NONE
of its own 25-Nov grid stories, so its closing claim ("Every story
here happened ... on Thursday 26 November 2026") is false for its own
grid. Our differentiator: a DATE CHECK that agrees with the grid
exactly.

## Map

9 pins (one per story cluster). Paris + London stay as grid cards —
at this scale the Europe blob cannot hold 4 pins without overlap,
and the judge dinged v13 for a cluttered map.

## Files

- `paint_n26.py` — renders `entry.png` (deterministic: no random, no
  network, no timestamps).
- `main.py` — copies the committed `entry.png` to `/output/entry.png`
  (never re-renders).
- `dev/prompt-v1.txt` — Khase's verbatim words governing this build.

## Duel record

(added after the gate runs)
