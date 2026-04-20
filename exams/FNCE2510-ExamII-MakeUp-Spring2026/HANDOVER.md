# FNCE 2510 — Exam II (Strategic Acquisitions), Make-Up — Spring 2026

**Author:** Lu Liu (with Claude Code)
**Created:** 2026-04-19
**Status:** Draft, awaiting review before student use

---

## Deliverables

The actual exam files live in Dropbox (not in this repo, to avoid syncing student-facing content through GitHub):

| File | Path |
|---|---|
| Exam (Word) | `Dropbox (Personal)/Lu AP/07_TEACHING/FNCE2510/2026 SPRING COURSE/Exams/Exam II - Strategic Acquisitions/FNCE2510 Exam II Make-Up Spring 2026.docx` |
| Solutions (Excel) | same folder, `…- Solutions.xlsx` |

Build artifacts kept in this repo (so the exam can be regenerated or tweaked):

| File | Purpose |
|---|---|
| `build_solutions.py` | Generates the solutions .xlsx with visible formulas (run with Anaconda Python). |
| `verify.py` | Independent recomputation of every numerical answer — run this after any edit to inputs. |

---

## How the make-up was constructed

The exam follows the **2025 final / 2025 makeup** template (most recent precedent). Per-question changes vs. that template:

| Q | Points | Change | Notes |
|---|---|---|---|
| Q1 | 4.5 | **NEW** MCQ on MAC clauses | Different scenario from 2025; tests that a valid MAC must be target-specific, durationally significant, material. **Answer: B**. |
| Q2 | 4.5 | **NEW** open question | Asks why target ARs are positive but acquirer ARs ≈ 0/negative *even when deals create value*. Different framing than 2025. |
| Q3 | 4.5 | **NEW** MCQ, same skill | Cost-of-capital / max-value-to-pay. Numbers + distractors changed. **Answer: A ($500m)**. |
| Q4 | 4.5 | **NEW** MCQ on collar | Replaces Figure 2 with a textual collar description ($20–$25 band) — slightly harder because students must visualize. **Answer: A**. |
| Q5 | 25 | Same structure, **new numbers** | Implied ER ≈ 0.41 vs. natural 0.25 — *opposite direction* from 2025 (where implied < natural). Data table is now a native Word table (was an embedded image). |
| Q6 | 32 | Same structure, **new numbers** | Engineered so deal is **EPS dilutive but A is better off** — counterintuitive; tests whether students grasp that EPS ≠ value creation. (2025 was accretive + better off, the easier case.) |
| Q7 | 45 | **5 sub-parts (a–e)** matching 2023 format | (a)–(c) standard; (d) all-cash vs. stock comparison; (e) packs three sub-questions (NI projection, year of accretion, max ER) into one part — this is the hardest. **2025 used 7 sub-parts; switched here per the d/e-harder framing.** |

### Difficulty calibration

Aimed for **harder than the median past exam, comparable to the hardest** (per the brief). The two pieces that lift difficulty most:

1. **Q6's counterintuitive verdict** (dilutive + better off). Easy to get the verdict half-right; full credit requires the explanation that synergies > premium → NPV-positive even with EPS dilution.
2. **Q7(e)** combining three sub-tasks — students must sequence them correctly: project NI → identify accretive year → solve max-ER equation at that year.

### Timing

~86 min of work for the prepared student vs. 90 min available. Tight but feasible — same envelope as past exams.

---

## Open items / things to sanity-check

- [ ] **Open the .docx in Word** and verify rendering. The OOXML was hand-written (no Office tooling on the build machine) and minimally formatted — most likely issue would be the Q7 (e) numbered sub-list.
- [ ] **Open the .xlsx in Excel** and hit F9 (or trust the file). Formulas were written via openpyxl but cached values aren't populated — Excel will compute on open.
- [ ] Decide whether to **paste the original Q4 collar figure** (Figure 2 from the 2025 makeup .docx) back in. The current text-only version is intentional but you may prefer the visual.
- [ ] Decide whether to **flip Q5's EBITDA contribution direction** back to match 2025 (implied < natural). Currently flipped for variety. To revert: in `build_solutions.py`, swap Acquirer EBITDA (1500) with Target EBITDA (800) — and update the Word doc Q5 table accordingly.
- [ ] Decide whether **Q7 should be split into 7 sub-parts** (matching 2025 structure) instead of 5. Trivial expansion of (e) into (e), (f), (g).
- [ ] **Q3** — added explicit "ignore taxes" instruction to remove ambiguity. Past exams left this implicit. Confirm this is OK pedagogically.

---

## How to regenerate / edit the solutions

The Word doc is hand-edited (open it in Word). The Excel solutions are generated:

```bash
"C:/Users/lliu1/Anaconda3/python.exe" build_solutions.py
"C:/Users/lliu1/Anaconda3/python.exe" verify.py    # confirms math
```

To change a number on the exam (e.g., Q7 cost savings from $150m to $200m):
1. Edit the corresponding `style_input(...)` line in `build_solutions.py`.
2. Re-run `build_solutions.py` — formulas will recompute.
3. Edit the matching number in the Word .docx by hand.
4. Re-run `verify.py` and check the new expected answers match what you intended.

---

## Environment quirks worth noting

- **No LibreOffice** on the build machine, so cached formula values aren't pre-computed in the .xlsx. Excel will compute on first open. (If you need the .xlsx to render correctly without Excel — e.g., for emailing a TA who only has Google Sheets — open it once in Excel and re-save.)
- **No pandoc / no node** on this machine, so the .docx was assembled from raw OOXML. This works but means heavy formatting (figures, complex tables) is painful — better to do that in Word directly.
- Anaconda's pip/conda are flagged as broken in CLAUDE.md memory, but **openpyxl 3.0.9 is already installed** and works fine. No need to install anything.
