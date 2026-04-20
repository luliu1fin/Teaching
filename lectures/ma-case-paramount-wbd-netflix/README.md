# FNCE2510 · The Battle for Warner Bros. Discovery
### A 90-minute Model UN–style live case study on the Paramount / WBD / Netflix M&A saga

**Instructor:** Prof. Lu Liu
**Course:** FNCE2510 — The Finance of Buyouts and Acquisitions
**Class size:** ~70 undergraduates
**Case freeze date:** February 21, 2026 (four days before the WBD board's Feb 26 "Superior Proposal" decision)

---

## Quick start for the day of class

1. **Open** `slide-deck.html` in Chrome or Edge. Press `F` for fullscreen. Use `→ / ←` to advance. The first 13 slides run the live class; slides 14–17 are the "what actually happened" reveal; slide 18 is closing questions; slide 19 is the thank-you.
2. **Print and distribute** from `pdf/`:
   - `pdf/student-netflix.pdf` × ~23 copies (distribute to one third of the class)
   - `pdf/student-wbd.pdf` × ~24 copies (the deciders — this camp votes)
   - `pdf/student-paramount.pdf` × ~23 copies
   - Consider using three colors of paper to speed camp recognition.
3. **Print and post** `pdf/placards.pdf` — one placard per camp, three pages total. Tape to walls or prop on tables to mark seating zones.
4. **Keep `pdf/facilitator-guide.pdf` open** on your phone/tablet. It has the full run-of-show, cast of characters, and glossary.
5. **Voting slips** for the WBD camp — print a simple half-sheet with three checkboxes: Netflix / Paramount / Reject both. Or copy the list from the facilitator guide, Block 5.

---

## Run-of-show at a glance (90 minutes)

| Block | Time | What |
|---|---|---|
| 1 — Setup | 0:00–0:05 | Frame the case, assign camps (slides 1–5) |
| 2 — Read + form groups | 0:05–0:15 | Silent read + groups of 4–5 pick ONE topic each (slide 6) |
| 3 — Deliberation | 0:15–0:30 | Groups prep a 2-min statement + defense (slide 7) |
| **4 — Presentations** | **0:30–1:20** | **5 topics × 10 min each** (slide 8) — 3 × 2-min statements + 4-min open floor |
| 5 — Vote | 1:20–1:26 | Netflix & Paramount closing args → WBD ballots (slide 9) |
| 6 — Reveal | 1:26–1:30 | "What actually happened" (slides 14–17); debrief (slide 18) |

Full timing, presentation order, cast of characters, and debrief cues: `facilitator-guide.md` / `pdf/facilitator-guide.pdf`.

---

## What each student receives

Each camp brief has the same structure so groups can coordinate across camps:

1. **§1 Who you are** — executives, role, stock listing
2. **§2 Strategic situation** — how you got to Feb 21, 2026
3. **§3 Key financials** — public metrics
4. **§4 Bull case** — arguments FOR your position (numbered, descriptive headings — e.g., *"Scale is existential"*)
5. **§5 Bear case / walk-away** — arguments against + your red lines
6. **§6 Negotiating posture** — how you carry yourself
7. **§7 Topic Prep** — your group's deliberation guide. Each group picks ONE of five topics (A–E), then prepares (1) a 2-min statement and (2) a defense against cross-exam. Includes a running-order table showing who leads/rebuts on each topic.
8. **§8 How the class ends** — closing argument + vote mechanics
9. **§9 Cross-examination — by topic** — specific questions each camp should expect on their chosen topic

All citations are inlined as footnotes at the bottom of each brief — students never need a separate source file.

---

## The five topics

Students pick ONE of these per group. Each is framed from their camp's POV in §7 of the brief.

| Code | Theme | Question |
|---|---|---|
| **A** | Strategic rationale | *"Why this deal, why now?"* |
| **B** | Value & financing | *"What's the right price — and how do you pay?"* |
| **C** | Regulatory & political risk | *"Can this deal actually close in 18 months?"* |
| **D** | Content, synergy, integration | *"Can the combined company actually work?"* |
| **E** | Walk-away / stand-alone | *"When do you walk?"* |

Running order per topic (fixed): **Lead (2 min) → Rebut (2 min) → WBD response (2 min) → 4 min open floor.**

---

## File inventory

### What you hand out or project

| File | Purpose | Print? |
|---|---|---|
| `slide-deck.html` | Projectable 19-slide deck (open in browser, press F for fullscreen) | No — project from browser |
| `pdf/student-netflix.pdf` | Netflix camp brief | Yes, ~23 copies |
| `pdf/student-wbd.pdf` | WBD camp brief | Yes, ~24 copies |
| `pdf/student-paramount.pdf` | Paramount camp brief | Yes, ~23 copies |
| `pdf/placards.pdf` | Three seating-zone placards (Netflix / WBD / Paramount) | Yes, print on landscape letter paper |
| `pdf/facilitator-guide.pdf` | Your run-of-show (optional, keep on phone/tablet) | Print if you prefer paper |
| `pdf/sources.pdf` | Master citation list (instructor reference only — students have sources inlined in their briefs) | Optional |

### Markdown sources (edit these; HTML regenerates automatically)

| File | Purpose |
|---|---|
| `00-facilitator-guide.md` | Run-of-show, cast of characters, glossary, debrief cues |
| `01-camp-netflix.md` | Netflix camp brief |
| `02-camp-wbd.md` | WBD camp brief |
| `03-camp-paramount.md` | Paramount camp brief |
| `04-slide-deck.md` | Slide deck outline (conceptual map; the actual deck is hand-edited in `slide-deck.html`) |
| `05-sources.md` | Master source list (instructor reference — sources are inlined in each brief) |

### Hand-edited HTML (not regenerated from markdown)

| File | Purpose |
|---|---|
| `slide-deck.html` | The projectable deck. Edit directly. Slide numbering auto-updates via embedded JS. |
| `placards.html` | Camp placards. Edit directly. |
| `index.html` | Optional landing page linking to all materials. |

### Build artifacts (regenerated)

| File | Source |
|---|---|
| `facilitator-guide.html` | from `00-facilitator-guide.md` |
| `student-netflix.html` | from `01-camp-netflix.md` |
| `student-wbd.html` | from `02-camp-wbd.md` |
| `student-paramount.html` | from `03-camp-paramount.md` |
| `sources.html` | from `05-sources.md` |
| `pdf/*.pdf` | from the corresponding `.html` files |

---

## Editing and regenerating

### Text edits

Always edit the markdown sources (`00-…`, `01-…`, etc.). The HTML and PDFs regenerate from those.

### Slide deck edits

`slide-deck.html` is hand-edited — do not regenerate it from `04-slide-deck.md`. The md file is a conceptual map that helps track intent; the source of truth for what's projected is the HTML. Slide numbers auto-update via embedded JS if you add or remove slides.

### Regenerate HTML from markdown

```bash
python build_html.py
```

Uses Python's `markdown` library. Handles tables, footnotes, and styled output via the CSS embedded in the script.

### Regenerate PDFs from HTML

```bash
# from the lecture folder, in Git Bash
CHROME="/c/Program Files/Google/Chrome/Application/chrome.exe"
BASE="C:/Users/lliu1/Documents/GitHub/Teaching/lectures/ma-case-paramount-wbd-netflix"
for h in student-netflix student-wbd student-paramount facilitator-guide placards sources; do
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
    --print-to-pdf="$BASE/pdf/$h.pdf" \
    "file:///$BASE/$h.html"
done
```

Chrome's headless mode respects the `@page` and print CSS, so margins and page breaks come out correctly.

---

## Design choices worth knowing

- **Case frozen at Feb 21, 2026** (not today). The WBD board's Feb 26 "Superior Proposal" declaration is the real decision point; freezing students four days before gives them the same information the board had without revealing the outcome.
- **One topic per group, not all five.** Groups pick one of A–E and focus hard. The camp coordinates so every topic is covered by at least one group. Groups prepare both a 2-minute statement (for when they're called) and a defense (for when they're cross-examined).
- **Presentation order is fixed per topic.** Lead is the camp with the strongest card on that topic; Rebut is the opposing suitor; WBD always closes. Open floor follows each round.
- **Balanced briefs.** Each camp has plausible bull/bear cases. There is no "right answer" before the vote; the reveal shows what the real board did.
- **All facts footnoted with sources inlined.** Each brief is self-contained — students never need a separate source file. Sources are public: Reuters, Bloomberg, Variety, CNBC, Hollywood Reporter, WBD/Netflix/Paramount IR, SEC filings. Footnote text is intentionally tiny (5px) so it doesn't distract from the brief itself.

---

## Environment notes (for this machine)

- Anaconda Python at `C:\Users\lliu1\anaconda3\python.exe` has the `markdown` library installed but `pip` and `conda` are broken (pyOpenSSL ABI mismatch), so new packages cannot be installed. `build_html.py` uses only already-installed modules.
- No Node.js or pandoc available. PDF conversion uses Chrome headless.
- Chrome is at `C:\Program Files\Google\Chrome\Application\chrome.exe`.

---

## Troubleshooting

- **Slide numbers look off.** They're auto-populated by JS. Reload the browser. If still wrong, check that `<div class="slide-num">…</div>` is inside each `<section class="slide">`.
- **PDF margins too tight.** Edit `@page { margin: … }` in each HTML's CSS, then re-run the Chrome command.
- **HTML renders but a citation footnote is broken.** Check that the footnote number in the body (e.g., `[^3]`) matches a `[^3]:` entry at the bottom of the same `.md` file. Sources are now inlined in each brief, not in a separate file.
- **Want to run the case in a different session/year.** Update the "as of February 21, 2026" framing in each brief's §2 and the case-frozen date on slide 1. Re-run `build_html.py` and the PDF conversion.

---

## Credits

Case materials assembled with Claude Code. Research drawn from public reporting (Reuters, Bloomberg, WSJ, Variety, CNBC, Hollywood Reporter, NYT DealBook, SEC filings, company press releases). All sources are inlined as footnotes in each camp brief; `05-sources.md` is a master reference for the instructor.
