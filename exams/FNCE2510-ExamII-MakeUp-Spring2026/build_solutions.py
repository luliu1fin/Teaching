"""Build the FNCE2510 Exam II Make-Up Spring 2026 solution workbook."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.utils import get_column_letter

OUT = r"C:\Users\lliu1\Dropbox (Personal)\Lu AP\07_TEACHING\FNCE2510\2026 SPRING COURSE\Exams\Exam II - Strategic Acquisitions\FNCE2510 Exam II Make-Up Spring 2026 - Solutions.xlsx"

# Color conventions: blue = hardcoded input, black = formula, green = cross-sheet link
BLUE = Font(name="Arial", size=10, color="0000FF")
BLACK = Font(name="Arial", size=10, color="000000")
BOLD = Font(name="Arial", size=10, bold=True, color="000000")
BOLD_BLUE = Font(name="Arial", size=10, bold=True, color="0000FF")
HEADER = Font(name="Arial", size=11, bold=True, color="FFFFFF")
SUBHEADER = Font(name="Arial", size=10, bold=True, color="000000")
ITALIC = Font(name="Arial", size=10, italic=True, color="666666")

HEADER_FILL = PatternFill("solid", fgColor="305496")
SUBHEAD_FILL = PatternFill("solid", fgColor="D9E1F2")
ANSWER_FILL = PatternFill("solid", fgColor="E2EFDA")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")

THIN = Side(border_style="thin", color="999999")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

# Number formats
DOLLAR0 = '"$"#,##0;("$"#,##0);-'
DOLLAR2 = '"$"#,##0.00;("$"#,##0.00);-'
NUMBER0 = '#,##0;(#,##0);-'
NUMBER2 = '#,##0.00;(#,##0.00);-'
PCT1 = '0.0%;(0.0%);-'
PCT2 = '0.00%;(0.00%);-'
RATIO = '0.0000'

wb = Workbook()
wb.remove(wb.active)


def style_input(c):
    c.font = BLUE
    c.fill = INPUT_FILL


def style_formula(c):
    c.font = BLACK


def style_answer(c):
    c.font = BOLD
    c.fill = ANSWER_FILL


def header_row(ws, row, text, span=2):
    c = ws.cell(row=row, column=1, value=text)
    c.font = HEADER
    c.fill = HEADER_FILL
    if span > 1:
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=span)


def subheader_row(ws, row, text, span=2):
    c = ws.cell(row=row, column=1, value=text)
    c.font = SUBHEADER
    c.fill = SUBHEAD_FILL
    if span > 1:
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=span)


# ============ Sheet: Q1-Q4 (MCQ + Open) ============
ws = wb.create_sheet("Q1-Q4")
ws.column_dimensions['A'].width = 80
ws.column_dimensions['B'].width = 20
ws.column_dimensions['C'].width = 20

header_row(ws, 1, "FNCE2510 Exam II Make-Up Spring 2026 — Solutions: Q1–Q4 (Part I, 18 pts total)", span=3)

# Q1
r = 3
subheader_row(ws, r, "Question 1 (4.5 points) — MCQ on MAC clauses", span=3); r += 1
ws.cell(row=r, column=1, value="Answer: [B] A material regulatory investigation initiated against the target after signing, with substantial evidence of long-term impairment to the target's core business.").font = BOLD
ws.cell(row=r, column=1).fill = ANSWER_FILL
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3); r += 1
ws.cell(row=r, column=1, value="Rationale: A valid MAC must be (i) target-specific (not industry-wide), (ii) durationally significant (long-term impairment, not short-term), and (iii) material in magnitude. (B) satisfies all three. (A) is industry-wide → typically excluded by carve-outs. (C) is a short-term price move, not a durationally significant change in the business. (D) is not material to the underlying business.").font = ITALIC
ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
ws.row_dimensions[r].height = 75; r += 2

# Q2
subheader_row(ws, r, "Question 2 (4.5 points) — Open: Asymmetric announcement returns", span=3); r += 1
ws.cell(row=r, column=1, value="Sample answer (any TWO of the following arguments earn full credit):").font = BOLD; r += 1
points_q2 = [
    "1) RELATIVE SIZE: Acquirers are typically much larger than targets. Even a deal that creates substantial total value generates only a small percentage gain when divided across the acquirer's larger market cap, while the same dollar gain is a much larger percentage of the target's smaller market cap.",
    "2) PREMIUM TRANSFER: Acquirers must pay an acquisition premium (typically 20–40%) to win the target. This premium transfers most of the expected synergy value from the acquirer to target shareholders, leaving the acquirer with minimal NPV per share.",
    "3) STOCK-FOR-STOCK SIGNALING: When acquirers use their own stock as currency, the market may interpret this as a signal that the acquirer's stock is overvalued (akin to a SEO), generating negative announcement returns even when the deal itself is value-creating.",
    "4) WINNER'S CURSE / COMPETITIVE BIDDING: In auctions or competitive deals, the winning bidder often pays the most, leaving little surplus value for its own shareholders.",
    "5) MARKET SKEPTICISM ABOUT SYNERGIES: Markets discount estimated synergies because management often over-estimates them (or fails to execute integration). Acquirer ARs reflect that haircut.",
]
for pt in points_q2:
    c = ws.cell(row=r, column=1, value=pt)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    ws.row_dimensions[r].height = 45; r += 1
r += 1

# Q3
subheader_row(ws, r, "Question 3 (4.5 points) — MCQ: Max value to pay (cost of capital)", span=3); r += 1
ws.cell(row=r, column=1, value="Inputs"); ws.cell(row=r, column=2, value="Value")
ws.cell(row=r, column=1).font = BOLD; ws.cell(row=r, column=2).font = BOLD; r += 1
ws.cell(row=r, column=1, value="Acquirer cost of equity"); style_input(ws.cell(row=r, column=2, value=0.12))
ws.cell(row=r, column=2).number_format = PCT1
acq_re_row = r; r += 1
ws.cell(row=r, column=1, value="Acquirer cost of debt (pre-tax)"); style_input(ws.cell(row=r, column=2, value=0.08))
ws.cell(row=r, column=2).number_format = PCT1
acq_rd_row = r; r += 1
ws.cell(row=r, column=1, value="Acquirer D/V"); style_input(ws.cell(row=r, column=2, value=0.40))
ws.cell(row=r, column=2).number_format = PCT1
acq_dv_row = r; r += 1
ws.cell(row=r, column=1, value="Target cost of equity (= target r_a since no debt)"); style_input(ws.cell(row=r, column=2, value=0.15))
ws.cell(row=r, column=2).number_format = PCT1
tgt_re_row = r; r += 1
ws.cell(row=r, column=1, value="Target operating income (perpetuity, $m)"); style_input(ws.cell(row=r, column=2, value=75))
ws.cell(row=r, column=2).number_format = DOLLAR0
opinc_row = r; r += 2

ws.cell(row=r, column=1, value="Calculations"); ws.cell(row=r, column=1).font = BOLD; r += 1
ws.cell(row=r, column=1, value="Max value = Operating income / Target r_a (use TARGET cost of capital)")
ws.cell(row=r, column=1).font = ITALIC; r += 1
ws.cell(row=r, column=1, value="Max value to pay (correct answer)")
fc = ws.cell(row=r, column=2, value=f"=B{opinc_row}/B{tgt_re_row}")
style_answer(fc); fc.number_format = DOLLAR0
ws.cell(row=r, column=3, value="[A] $500.0m"); ws.cell(row=r, column=3).font = BOLD
r += 2

ws.cell(row=r, column=1, value="Distractors:"); ws.cell(row=r, column=1).font = BOLD; r += 1
ws.cell(row=r, column=1, value="[B] $625m = Op Inc / Acq cost of equity (uses ACQ r_E — wrong)")
ws.cell(row=r, column=2, value=f"=B{opinc_row}/B{acq_re_row}").number_format = DOLLAR0
r += 1
ws.cell(row=r, column=1, value="[C] $721.2m = Op Inc / Acq pre-tax WACC (uses ACQ WACC — wrong)")
ws.cell(row=r, column=2, value=f"=B{opinc_row}/(B{acq_re_row}*(1-B{acq_dv_row})+B{acq_rd_row}*B{acq_dv_row})").number_format = DOLLAR2
r += 1
ws.cell(row=r, column=1, value="[D] $750m = Op Inc / 10% (mixed/wrong)")
ws.cell(row=r, column=2, value=f"=B{opinc_row}/0.10").number_format = DOLLAR0
r += 2

# Q4
subheader_row(ws, r, "Question 4 (4.5 points) — MCQ: Collar interpretation", span=3); r += 1
ws.cell(row=r, column=1, value="Answer: [A] The exchange ratio stays fixed if the acquirer share price at closing is between $20 and $25.").font = BOLD
ws.cell(row=r, column=1).fill = ANSWER_FILL
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3); r += 1
explanation = (
    "Rationale: Within the collar band ($20–$25), the exchange ratio is FIXED at 1.0 (so payoff floats with A's price). "
    "Below $20, the target's payoff is FIXED at $20 → A must issue MORE shares as price falls → A faces dilution (not protected) → [B] FALSE. "
    "Above $25, the target's payoff is FIXED at $25 → T's payoff is capped (not exposed to A price risk) → [C] FALSE. "
    "Therefore [A] is the only correct statement."
)
ws.cell(row=r, column=1, value=explanation).font = ITALIC
ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
ws.row_dimensions[r].height = 65; r += 1


# ============ Sheet: Q5 ============
ws = wb.create_sheet("Q5")
ws.column_dimensions['A'].width = 38
for col in ['B','C','D','E','F']:
    ws.column_dimensions[col].width = 16

header_row(ws, 1, "Question 5 (25 points) — % EBITDA Contribution & Implied Exchange Ratio", span=4)

# Inputs
r = 3
subheader_row(ws, r, "Inputs (Table 1 from exam — $ in millions)", span=4); r += 1
ws.cell(row=r, column=1, value="").font = BOLD
ws.cell(row=r, column=2, value="Acquirer").font = BOLD
ws.cell(row=r, column=2).alignment = Alignment(horizontal="center")
ws.cell(row=r, column=3, value="Target").font = BOLD
ws.cell(row=r, column=3).alignment = Alignment(horizontal="center")
r += 1
labels_data = [
    ("Current share price ($)", 80.00, 20.00, NUMBER2),
    ("Fully diluted shares (m)", 150, 200, NUMBER0),
    ("Net debt ($m)", 3000, 1500, NUMBER0),
    ("EBITDA ($m)", 1500, 800, NUMBER0),
    ("Net income ($m)", 500, 240, NUMBER0),
]
input_rows = {}
for label, a_val, t_val, fmt in labels_data:
    ws.cell(row=r, column=1, value=label)
    ca = ws.cell(row=r, column=2, value=a_val); style_input(ca); ca.number_format = fmt
    ct = ws.cell(row=r, column=3, value=t_val); style_input(ct); ct.number_format = fmt
    input_rows[label] = r
    r += 1

# Convenience refs
ASP = f"B{input_rows['Current share price ($)']}"
TSP = f"C{input_rows['Current share price ($)']}"
ASH = f"B{input_rows['Fully diluted shares (m)']}"
TSH = f"C{input_rows['Fully diluted shares (m)']}"
AND_ = f"B{input_rows['Net debt ($m)']}"
TND = f"C{input_rows['Net debt ($m)']}"
AEB = f"B{input_rows['EBITDA ($m)']}"
TEB = f"C{input_rows['EBITDA ($m)']}"

r += 1
subheader_row(ws, r, "Step 1: Compute market caps and combined firm value", span=4); r += 1

ws.cell(row=r, column=1, value="Market cap ($m)")
fa = ws.cell(row=r, column=2, value=f"={ASP}*{ASH}"); style_formula(fa); fa.number_format = NUMBER0
ft = ws.cell(row=r, column=3, value=f"={TSP}*{TSH}"); style_formula(ft); ft.number_format = NUMBER0
mcap_row = r; r += 1

ws.cell(row=r, column=1, value="Firm value (Mcap + Net debt, $m)")
fa = ws.cell(row=r, column=2, value=f"=B{mcap_row}+{AND_}"); style_formula(fa); fa.number_format = NUMBER0
ft = ws.cell(row=r, column=3, value=f"=C{mcap_row}+{TND}"); style_formula(ft); ft.number_format = NUMBER0
fv_row = r; r += 1

ws.cell(row=r, column=1, value="Combined firm value ($m)")
fc = ws.cell(row=r, column=2, value=f"=B{fv_row}+C{fv_row}"); style_answer(fc); fc.number_format = NUMBER0
combfv_row = r; r += 1

ws.cell(row=r, column=1, value="Combined equity value ($m)")
fc = ws.cell(row=r, column=2, value=f"=B{mcap_row}+C{mcap_row}"); style_answer(fc); fc.number_format = NUMBER0
combeq_row = r; r += 2

subheader_row(ws, r, "Step 2: % EBITDA contribution", span=4); r += 1
ws.cell(row=r, column=1, value="% EBITDA contributed by Acquirer")
fc = ws.cell(row=r, column=2, value=f"={AEB}/({AEB}+{TEB})"); style_answer(fc); fc.number_format = PCT2
acq_eb_pct_row = r; r += 1
ws.cell(row=r, column=1, value="% EBITDA contributed by Target")
fc = ws.cell(row=r, column=2, value=f"={TEB}/({AEB}+{TEB})"); style_answer(fc); fc.number_format = PCT2
tgt_eb_pct_row = r; r += 2

subheader_row(ws, r, "Step 3: Allocate combined firm value by EBITDA contribution → Implied A equity value", span=4); r += 1
ws.cell(row=r, column=1, value="Acquirer firm value (EBITDA-based) ($m)")
fc = ws.cell(row=r, column=2, value=f"=B{combfv_row}*B{acq_eb_pct_row}"); style_formula(fc); fc.number_format = NUMBER2
acq_ebfv_row = r; r += 1
ws.cell(row=r, column=1, value="Implied Acquirer equity value (= EBITDA-based FV − Acq net debt)")
fc = ws.cell(row=r, column=2, value=f"=B{acq_ebfv_row}-{AND_}"); style_answer(fc); fc.number_format = NUMBER2
acq_eq_row = r; r += 1
ws.cell(row=r, column=1, value="Acquirer ownership share of combined equity")
fc = ws.cell(row=r, column=2, value=f"=B{acq_eq_row}/B{combeq_row}"); style_answer(fc); fc.number_format = PCT2
acq_own_row = r; r += 2

subheader_row(ws, r, "Step 4: Implied exchange ratio", span=4); r += 1
ws.cell(row=r, column=1, value="Pro forma total shares outstanding (m) = Acq shares / Acq ownership")
fc = ws.cell(row=r, column=2, value=f"={ASH}/B{acq_own_row}"); style_formula(fc); fc.number_format = NUMBER2
proforma_row = r; r += 1
ws.cell(row=r, column=1, value="Implied new shares issued to Target (m)")
fc = ws.cell(row=r, column=2, value=f"=B{proforma_row}-{ASH}"); style_formula(fc); fc.number_format = NUMBER2
new_sh_row = r; r += 1
ws.cell(row=r, column=1, value="Implied exchange ratio = New shares / Target shares")
fc = ws.cell(row=r, column=2, value=f"=B{new_sh_row}/{TSH}"); style_answer(fc); fc.number_format = RATIO
imp_er_row = r; r += 2

subheader_row(ws, r, "Step 5: Compare to natural exchange ratio (based on share prices)", span=4); r += 1
ws.cell(row=r, column=1, value="Natural exchange ratio = Target price / Acquirer price")
fc = ws.cell(row=r, column=2, value=f"={TSP}/{ASP}"); style_answer(fc); fc.number_format = RATIO
nat_er_row = r; r += 1

ws.cell(row=r, column=1, value="Comparison")
fc = ws.cell(row=r, column=2, value=f'=IF(B{imp_er_row}>B{nat_er_row},"Implied > Natural","Implied <= Natural")')
fc.font = BOLD; r += 1
ws.cell(row=r, column=1, value=(
    "Interpretation: The implied EBITDA-based exchange ratio (≈ 0.41) is HIGHER than the natural ratio (0.25). "
    "This means the target contributes a LARGER share of EBITDA than its market-cap weight would suggest — "
    "the target trades at a lower EV/EBITDA multiple than the acquirer. On a contribution basis, target "
    "shareholders should receive MORE acquirer shares per target share than the natural (price-based) ratio implies."
)).font = ITALIC
ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
ws.row_dimensions[r].height = 70


# ============ Sheet: Q6 ============
ws = wb.create_sheet("Q6")
ws.column_dimensions['A'].width = 50
for col in ['B','C','D','E']:
    ws.column_dimensions[col].width = 16

header_row(ws, 1, "Question 6 (32 points) — Stock-financed merger, EPS analysis", span=4)

r = 3
subheader_row(ws, r, "Inputs", span=4); r += 1
ws.cell(row=r, column=2, value="A Corp").font = BOLD
ws.cell(row=r, column=2).alignment = Alignment(horizontal="center")
ws.cell(row=r, column=3, value="B Inc").font = BOLD
ws.cell(row=r, column=3).alignment = Alignment(horizontal="center")
r += 1
ws.cell(row=r, column=1, value="EPS ($)")
ca = ws.cell(row=r, column=2, value=3.00); style_input(ca); ca.number_format = NUMBER2
cb = ws.cell(row=r, column=3, value=2.00); style_input(cb); cb.number_format = NUMBER2
eps_row = r; r += 1
ws.cell(row=r, column=1, value="Shares outstanding (m)")
ca = ws.cell(row=r, column=2, value=25); style_input(ca); ca.number_format = NUMBER0
cb = ws.cell(row=r, column=3, value=8); style_input(cb); cb.number_format = NUMBER0
sh_row = r; r += 1
ws.cell(row=r, column=1, value="Share price ($)")
ca = ws.cell(row=r, column=2, value=36); style_input(ca); ca.number_format = NUMBER2
cb = ws.cell(row=r, column=3, value=20); style_input(cb); cb.number_format = NUMBER2
px_row = r; r += 2

ws.cell(row=r, column=1, value="Premium offered for B (in part b–e)")
cp = ws.cell(row=r, column=2, value=0.30); style_input(cp); cp.number_format = PCT1
prem_row = r; r += 1
ws.cell(row=r, column=1, value="PV of expected long-term synergies ($m)")
cs = ws.cell(row=r, column=2, value=80); style_input(cs); cs.number_format = NUMBER0
syn_row = r; r += 2

# Pre-merger metrics
subheader_row(ws, r, "Pre-merger totals", span=4); r += 1
ws.cell(row=r, column=1, value="Total earnings ($m)")
fa = ws.cell(row=r, column=2, value=f"=B{eps_row}*B{sh_row}"); style_formula(fa); fa.number_format = NUMBER2
fb = ws.cell(row=r, column=3, value=f"=C{eps_row}*C{sh_row}"); style_formula(fb); fb.number_format = NUMBER2
fc = ws.cell(row=r, column=4, value=f"=B{r}+C{r}"); style_formula(fc); fc.number_format = NUMBER2
ws.cell(row=r, column=4).font = BOLD
total_earn_row = r; r += 1

ws.cell(row=r, column=1, value="Total market value ($m)")
fa = ws.cell(row=r, column=2, value=f"=B{px_row}*B{sh_row}"); style_formula(fa); fa.number_format = NUMBER0
fb = ws.cell(row=r, column=3, value=f"=C{px_row}*C{sh_row}"); style_formula(fb); fb.number_format = NUMBER0
fc = ws.cell(row=r, column=4, value=f"=B{r}+C{r}"); style_formula(fc); fc.number_format = NUMBER0
ws.cell(row=r, column=4).font = BOLD
total_val_row = r; r += 2

# Part a: no premium, no synergies
subheader_row(ws, r, "(a) No premium, no synergies (7 pts)", span=4); r += 1
ws.cell(row=r, column=1, value="Exchange ratio (no premium) = B price / A price")
fc = ws.cell(row=r, column=2, value=f"=C{px_row}/B{px_row}"); style_formula(fc); fc.number_format = RATIO
era_row = r; r += 1
ws.cell(row=r, column=1, value="New shares issued by A (m)")
fc = ws.cell(row=r, column=2, value=f"=B{era_row}*C{sh_row}"); style_formula(fc); fc.number_format = NUMBER2
newsh_a_row = r; r += 1
ws.cell(row=r, column=1, value="Total shares post-merger (m)")
fc = ws.cell(row=r, column=2, value=f"=B{sh_row}+B{newsh_a_row}"); style_formula(fc); fc.number_format = NUMBER2
totsh_a_row = r; r += 1
ws.cell(row=r, column=1, value="Post-merger EPS ($) — answer")
fc = ws.cell(row=r, column=2, value=f"=D{total_earn_row}/B{totsh_a_row}"); style_answer(fc); fc.number_format = NUMBER2
eps_a_row = r; r += 1
ws.cell(row=r, column=1, value="Post-merger price per share ($)")
fc = ws.cell(row=r, column=2, value=f"=D{total_val_row}/B{totsh_a_row}"); style_answer(fc); fc.number_format = NUMBER2
px_a_row = r; r += 1
ws.cell(row=r, column=1, value="Post-merger P/E ratio — answer")
fc = ws.cell(row=r, column=2, value=f"=B{px_a_row}/B{eps_a_row}"); style_answer(fc); fc.number_format = NUMBER2
pe_a_row = r; r += 2

# Part b: with premium and synergies, post-merger EPS
subheader_row(ws, r, "(b) With 30% premium and $80m synergies — post-merger EPS (8 pts)", span=4); r += 1
ws.cell(row=r, column=1, value="B offer price (= B price × (1 + premium))")
fc = ws.cell(row=r, column=2, value=f"=C{px_row}*(1+B{prem_row})"); style_formula(fc); fc.number_format = NUMBER2
b_offer_row = r; r += 1
ws.cell(row=r, column=1, value="Exchange ratio (with premium) = Offer price / A price")
fc = ws.cell(row=r, column=2, value=f"=B{b_offer_row}/B{px_row}"); style_formula(fc); fc.number_format = RATIO
erb_row = r; r += 1
ws.cell(row=r, column=1, value="New shares issued by A (m)")
fc = ws.cell(row=r, column=2, value=f"=B{erb_row}*C{sh_row}"); style_formula(fc); fc.number_format = NUMBER2
newsh_b_row = r; r += 1
ws.cell(row=r, column=1, value="Total shares post-merger (m)")
fc = ws.cell(row=r, column=2, value=f"=B{sh_row}+B{newsh_b_row}"); style_formula(fc); fc.number_format = NUMBER2
totsh_b_row = r; r += 1
ws.cell(row=r, column=1, value="Post-merger EPS ($) — answer")
fc = ws.cell(row=r, column=2, value=f"=D{total_earn_row}/B{totsh_b_row}"); style_answer(fc); fc.number_format = NUMBER2
eps_b_row = r; r += 2

# Part c: B Inc post-announcement
subheader_row(ws, r, "(c) B Inc price after announcement (7 pts)", span=4); r += 1
ws.cell(row=r, column=1, value="Total combined value with synergies ($m)")
fc = ws.cell(row=r, column=2, value=f"=D{total_val_row}+B{syn_row}"); style_formula(fc); fc.number_format = NUMBER2
combval_row = r; r += 1
ws.cell(row=r, column=1, value="Post-merger price per (combined) share ($)")
fc = ws.cell(row=r, column=2, value=f"=B{combval_row}/B{totsh_b_row}"); style_formula(fc); fc.number_format = NUMBER2
px_post_row = r; r += 1
ws.cell(row=r, column=1, value="B Inc post-announcement value per old B share ($) = ER × post price — answer")
fc = ws.cell(row=r, column=2, value=f"=B{erb_row}*B{px_post_row}"); style_answer(fc); fc.number_format = NUMBER2
b_post_row = r; r += 1
ws.cell(row=r, column=1, value="B Inc price change (%) — answer")
fc = ws.cell(row=r, column=2, value=f"=B{b_post_row}/C{px_row}-1"); style_answer(fc); fc.number_format = PCT2
b_chg_row = r; r += 2

# Part d: A Corp post-announcement
subheader_row(ws, r, "(d) A Corp price after announcement (7 pts)", span=4); r += 1
ws.cell(row=r, column=1, value="A Corp post-announcement price per share ($) — answer")
fc = ws.cell(row=r, column=2, value=f"=B{px_post_row}"); style_answer(fc); fc.number_format = NUMBER2
a_post_row = r; r += 1
ws.cell(row=r, column=1, value="A Corp price change (%) — answer")
fc = ws.cell(row=r, column=2, value=f"=B{a_post_row}/B{px_row}-1"); style_answer(fc); fc.number_format = PCT2
a_chg_row = r; r += 2

# Part e: accretive/dilutive analysis
subheader_row(ws, r, "(e) Accretive/dilutive + welfare (3 pts)", span=4); r += 1
ws.cell(row=r, column=1, value="EPS change vs A's stand-alone EPS")
fc = ws.cell(row=r, column=2, value=f"=B{eps_b_row}-B{eps_row}"); style_formula(fc); fc.number_format = NUMBER2
r += 1
ws.cell(row=r, column=1, value="EPS verdict")
fc = ws.cell(row=r, column=2, value=f'=IF(B{eps_b_row}>B{eps_row},"Accretive","Dilutive")'); fc.font = BOLD; fc.fill = ANSWER_FILL
r += 1
ws.cell(row=r, column=1, value="Welfare verdict (price change positive?)")
fc = ws.cell(row=r, column=2, value=f'=IF(B{a_post_row}>B{px_row},"Better off","Worse off")'); fc.font = BOLD; fc.fill = ANSWER_FILL
r += 1
ws.cell(row=r, column=1, value=(
    "Sample answer: The deal is EPS DILUTIVE (post-merger EPS ≈ $2.96 < $3.00 stand-alone) "
    "but A Corp's shareholders are BETTER OFF (post price ≈ $37.04 > $36 pre). "
    "This is a classic teaching case: EPS dilution arises mechanically because A buys a lower-P/E firm at a "
    "premium and synergies do not affect CURRENT earnings. However, the long-term synergies ($80m) exceed the "
    "premium paid to B shareholders (~$48m), making the deal NPV-positive — so A's share PRICE rises. "
    "EPS accretion/dilution is a poor measure of value creation here."
)).font = ITALIC
ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
ws.row_dimensions[r].height = 100


# ============ Sheet: Q7 ============
ws = wb.create_sheet("Q7")
ws.column_dimensions['A'].width = 60
for col in ['B','C','D','E','F']:
    ws.column_dimensions[col].width = 14

header_row(ws, 1, "Question 7 (45 points) — Synergy valuation, ownership, EPS accretion", span=5)

# Inputs
r = 3
subheader_row(ws, r, "Inputs", span=5); r += 1
ws.cell(row=r, column=2, value="B (Buyer)").font = BOLD; ws.cell(row=r, column=2).alignment = Alignment(horizontal="center")
ws.cell(row=r, column=3, value="S (Seller)").font = BOLD; ws.cell(row=r, column=3).alignment = Alignment(horizontal="center")
r += 1
ws.cell(row=r, column=1, value="Shares outstanding (m)")
cb = ws.cell(row=r, column=2, value=100); style_input(cb); cb.number_format = NUMBER0
cs = ws.cell(row=r, column=3, value=80); style_input(cs); cs.number_format = NUMBER0
sh_row = r; r += 1
ws.cell(row=r, column=1, value="Pre-deal share price ($)")
cb = ws.cell(row=r, column=2, value=30); style_input(cb); cb.number_format = NUMBER2
cs = ws.cell(row=r, column=3, value=25); style_input(cs); cs.number_format = NUMBER2
px_row = r; r += 1
ws.cell(row=r, column=1, value="r_a (cost of capital)")
cb = ws.cell(row=r, column=2, value=0.09); style_input(cb); cb.number_format = PCT1
cs = ws.cell(row=r, column=3, value=0.14); style_input(cs); cs.number_format = PCT1
ra_row = r; r += 2

ws.cell(row=r, column=1, value="Pre-tax cost savings — year 2 ($m)")
ci = ws.cell(row=r, column=2, value=150); style_input(ci); ci.number_format = NUMBER0
cs2_row = r; r += 1
ws.cell(row=r, column=1, value="Pre-tax cost savings — year 3 ($m)")
ci = ws.cell(row=r, column=2, value=150); style_input(ci); ci.number_format = NUMBER0
cs3_row = r; r += 1
ws.cell(row=r, column=1, value="Pre-tax growth rate of cost savings (year 4+)")
ci = ws.cell(row=r, column=2, value=0.02); style_input(ci); ci.number_format = PCT1
g_row = r; r += 1
ws.cell(row=r, column=1, value="One-time pre-tax cost — year 0 ($m)")
ci = ws.cell(row=r, column=2, value=250); style_input(ci); ci.number_format = NUMBER0
oc_row = r; r += 1
ws.cell(row=r, column=1, value="Tax rate")
ci = ws.cell(row=r, column=2, value=0.25); style_input(ci); ci.number_format = PCT1
tx_row = r; r += 2

# Part a: NPV of synergies + combined equity value
subheader_row(ws, r, "(a) Combined equity value of merged firm (9 pts)", span=5); r += 1
ws.cell(row=r, column=1, value="Year").font = BOLD
for j, y in enumerate([0, 1, 2, 3]):
    c = ws.cell(row=r, column=2+j, value=y); c.font = BOLD; c.alignment = Alignment(horizontal="center")
yr_row = r; r += 1

ws.cell(row=r, column=1, value="Pre-tax synergy CF ($m)")
ws.cell(row=r, column=2, value=f"=-B{oc_row}").number_format = NUMBER0  # year 0
ws.cell(row=r, column=3, value=0).number_format = NUMBER0  # year 1
ws.cell(row=r, column=4, value=f"=B{cs2_row}").number_format = NUMBER0  # year 2
ws.cell(row=r, column=5, value=f"=B{cs3_row}").number_format = NUMBER0  # year 3
pre_cf_row = r; r += 1

ws.cell(row=r, column=1, value="After-tax synergy CF ($m) = Pre-tax × (1 − tax)")
for j in range(4):
    col = 2 + j
    fc = ws.cell(row=r, column=col, value=f"={get_column_letter(col)}{pre_cf_row}*(1-B{tx_row})")
    fc.number_format = NUMBER2
at_cf_row = r; r += 1

ws.cell(row=r, column=1, value="Terminal value at end of year 3 ($m) = CF3 grown × (1 − tax) / (r_a,S − g)")
fc = ws.cell(row=r, column=5, value=f"=(B{cs3_row}*(1+B{g_row}))*(1-B{tx_row})/(C{ra_row}-B{g_row})")
style_formula(fc); fc.number_format = NUMBER2
tv_row = r; r += 1

ws.cell(row=r, column=1, value="Total CF for valuation ($m)")
for j in range(4):
    col = 2 + j
    if j == 3:
        fc = ws.cell(row=r, column=col, value=f"={get_column_letter(col)}{at_cf_row}+{get_column_letter(col)}{tv_row}")
    else:
        fc = ws.cell(row=r, column=col, value=f"={get_column_letter(col)}{at_cf_row}")
    fc.number_format = NUMBER2
    fc.font = BOLD
total_cf_row = r; r += 1

ws.cell(row=r, column=1, value="PV of synergies (at S's r_a, year 0) ($m) — uses NPV (yr1+) + yr0 CF")
fc = ws.cell(row=r, column=2, value=f"=NPV(C{ra_row},C{total_cf_row}:E{total_cf_row})+B{total_cf_row}")
style_answer(fc); fc.number_format = NUMBER2
pv_syn_row = r; r += 2

ws.cell(row=r, column=1, value="Pre-deal value of B (Mcap) ($m)")
fc = ws.cell(row=r, column=2, value=f"=B{sh_row}*B{px_row}"); style_formula(fc); fc.number_format = NUMBER0
b_mcap_row = r; r += 1
ws.cell(row=r, column=1, value="Pre-deal value of S (Mcap) ($m)")
fc = ws.cell(row=r, column=2, value=f"=C{sh_row}*C{px_row}"); style_formula(fc); fc.number_format = NUMBER0
s_mcap_row = r; r += 1
ws.cell(row=r, column=1, value="Combined equity value of merged firm ($m) — answer (a)")
fc = ws.cell(row=r, column=2, value=f"=B{b_mcap_row}+B{s_mcap_row}+B{pv_syn_row}")
style_answer(fc); fc.number_format = NUMBER2
comb_eq_row = r; r += 2

# Part b: ER=1, ownership, premium
subheader_row(ws, r, "(b) Stock offer at ER = 1 (8 pts)", span=5); r += 1
ws.cell(row=r, column=1, value="Exchange ratio offered")
ci = ws.cell(row=r, column=2, value=1.0); style_input(ci); ci.number_format = RATIO
er_row = r; r += 1
ws.cell(row=r, column=1, value="New B shares issued (m) = ER × S shares")
fc = ws.cell(row=r, column=2, value=f"=B{er_row}*C{sh_row}"); style_formula(fc); fc.number_format = NUMBER2
new_sh_row = r; r += 1
ws.cell(row=r, column=1, value="Total combined shares (m)")
fc = ws.cell(row=r, column=2, value=f"=B{sh_row}+B{new_sh_row}"); style_formula(fc); fc.number_format = NUMBER2
tot_sh_row = r; r += 1
ws.cell(row=r, column=1, value="B ownership %")
fc = ws.cell(row=r, column=2, value=f"=B{sh_row}/B{tot_sh_row}"); style_answer(fc); fc.number_format = PCT2
b_own_row = r; r += 1
ws.cell(row=r, column=1, value="S ownership %")
fc = ws.cell(row=r, column=2, value=f"=B{new_sh_row}/B{tot_sh_row}"); style_answer(fc); fc.number_format = PCT2
s_own_row = r; r += 1
ws.cell(row=r, column=1, value="Offer value (S evaluated at B's pre-deal price) ($m) — answer")
fc = ws.cell(row=r, column=2, value=f"=B{new_sh_row}*B{px_row}"); style_answer(fc); fc.number_format = NUMBER2
offer_val_row = r; r += 1
ws.cell(row=r, column=1, value="Implied offer premium = Offer value / S Mcap − 1 — answer")
fc = ws.cell(row=r, column=2, value=f"=B{offer_val_row}/B{s_mcap_row}-1"); style_answer(fc); fc.number_format = PCT2
prem_row = r; r += 2

# Part c: synergy share to S (stock offer)
subheader_row(ws, r, "(c) Synergy share to S under stock offer (8 pts)", span=5); r += 1
ws.cell(row=r, column=1, value="S's payoff post-deal (= S ownership × combined equity value) ($m)")
fc = ws.cell(row=r, column=2, value=f"=B{s_own_row}*B{comb_eq_row}"); style_formula(fc); fc.number_format = NUMBER2
s_pay_row = r; r += 1
ws.cell(row=r, column=1, value="S's gain ($m) = post-deal payoff − pre-deal Mcap")
fc = ws.cell(row=r, column=2, value=f"=B{s_pay_row}-B{s_mcap_row}"); style_formula(fc); fc.number_format = NUMBER2
s_gain_row = r; r += 1
ws.cell(row=r, column=1, value="S's share of synergy gains (%) — answer (c)")
fc = ws.cell(row=r, column=2, value=f"=B{s_gain_row}/B{pv_syn_row}"); style_answer(fc); fc.number_format = PCT2
s_share_row = r; r += 2

# Part d: all-cash at same premium
subheader_row(ws, r, "(d) All-cash offer at same premium (10 pts)", span=5); r += 1
ws.cell(row=r, column=1, value="Cash paid to S ($m) = S Mcap × (1 + premium)")
fc = ws.cell(row=r, column=2, value=f"=B{s_mcap_row}*(1+B{prem_row})"); style_formula(fc); fc.number_format = NUMBER2
cash_row = r; r += 1
ws.cell(row=r, column=1, value="B's post-deal equity value ($m) = Combined equity − cash to S")
fc = ws.cell(row=r, column=2, value=f"=B{comb_eq_row}-B{cash_row}"); style_formula(fc); fc.number_format = NUMBER2
b_post_row = r; r += 1
ws.cell(row=r, column=1, value="B's post-deal price per share ($) = B equity / B shares — answer (d-i)")
fc = ws.cell(row=r, column=2, value=f"=B{b_post_row}/B{sh_row}"); style_answer(fc); fc.number_format = NUMBER2
b_post_px_row = r; r += 1
ws.cell(row=r, column=1, value="B's share price change (%)")
fc = ws.cell(row=r, column=2, value=f"=B{b_post_px_row}/B{px_row}-1"); style_formula(fc); fc.number_format = PCT2
r += 1
ws.cell(row=r, column=1, value="S's gain in cash deal ($m) = cash − pre-deal Mcap")
fc = ws.cell(row=r, column=2, value=f"=B{cash_row}-B{s_mcap_row}"); style_formula(fc); fc.number_format = NUMBER2
s_gain_cash_row = r; r += 1
ws.cell(row=r, column=1, value="S's share of synergy gains (%) — answer (d-ii)")
fc = ws.cell(row=r, column=2, value=f"=B{s_gain_cash_row}/B{pv_syn_row}"); style_answer(fc); fc.number_format = PCT2
r += 1
ws.cell(row=r, column=1, value=(
    "Why the difference vs (c): In a STOCK deal, S shareholders own ~44% of the combined entity → they capture "
    "~44% of the entire synergy NPV (a much larger share than the offered premium implies). In a CASH deal, S "
    "shareholders only receive the fixed cash premium and exit — they capture only the premium itself, with all "
    "remaining synergy value flowing to B shareholders."
)).font = ITALIC
ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
ws.row_dimensions[r].height = 70; r += 2

# Part e: NI / EPS accretion / max ER
subheader_row(ws, r, "(e) Net income, EPS accretion, max ER (10 pts)", span=5); r += 1
ws.cell(row=r, column=1, value="B's flat NI contribution per year ($m)")
ci = ws.cell(row=r, column=2, value=200); style_input(ci); ci.number_format = NUMBER0
b_ni_row = r; r += 1
ws.cell(row=r, column=1, value="S's flat NI contribution per year ($m)")
ci = ws.cell(row=r, column=2, value=100); style_input(ci); ci.number_format = NUMBER0
s_ni_row = r; r += 2

ws.cell(row=r, column=1, value="Year").font = BOLD
for j, y in enumerate([0, 1, 2, 3]):
    c = ws.cell(row=r, column=2+j, value=y); c.font = BOLD; c.alignment = Alignment(horizontal="center")
yr2_row = r; r += 1

ws.cell(row=r, column=1, value="B's NI contribution ($m)")
for j in range(4):
    fc = ws.cell(row=r, column=2+j, value=f"=B{b_ni_row}"); fc.number_format = NUMBER2
b_ni_yr_row = r; r += 1

ws.cell(row=r, column=1, value="S's NI contribution ($m)")
for j in range(4):
    fc = ws.cell(row=r, column=2+j, value=f"=B{s_ni_row}"); fc.number_format = NUMBER2
s_ni_yr_row = r; r += 1

ws.cell(row=r, column=1, value="After-tax synergy CF (excl TV) ($m) [from above]")
for j in range(4):
    col = 2 + j
    fc = ws.cell(row=r, column=col, value=f"={get_column_letter(col)}{at_cf_row}")
    fc.number_format = NUMBER2
syn_yr_row = r; r += 1

ws.cell(row=r, column=1, value="Total post-merger NI ($m) — answer (e-i)")
for j in range(4):
    col = 2 + j
    fc = ws.cell(row=r, column=col, value=f"={get_column_letter(col)}{b_ni_yr_row}+{get_column_letter(col)}{s_ni_yr_row}+{get_column_letter(col)}{syn_yr_row}")
    style_answer(fc); fc.number_format = NUMBER2
tot_ni_row = r; r += 2

ws.cell(row=r, column=1, value="B's stand-alone EPS ($) = B's NI / B's shares")
fc = ws.cell(row=r, column=2, value=f"=B{b_ni_row}/B{sh_row}"); style_formula(fc); fc.number_format = NUMBER2
b_sa_eps_row = r; r += 1

ws.cell(row=r, column=1, value="Pro forma EPS by year (with ER=1) ($)")
for j in range(4):
    col = 2 + j
    fc = ws.cell(row=r, column=col, value=f"={get_column_letter(col)}{tot_ni_row}/B{tot_sh_row}")
    fc.number_format = NUMBER2
pf_eps_row = r; r += 1

ws.cell(row=r, column=1, value="Accretive flag (1 = accretive vs B stand-alone)")
for j in range(4):
    col = 2 + j
    fc = ws.cell(row=r, column=col, value=f"=IF({get_column_letter(col)}{pf_eps_row}>B{b_sa_eps_row},1,0)")
acc_row = r; r += 1

ws.cell(row=r, column=1, value="First year deal turns EPS accretive — answer (e-ii)")
fc = ws.cell(row=r, column=2, value=f"=MATCH(1,B{acc_row}:E{acc_row},0)-1")
style_answer(fc); fc.number_format = NUMBER0
first_acc_row = r; r += 2

ws.cell(row=r, column=1, value="At Year 2 (the first accretive year), max total shares for accretion (m)")
fc = ws.cell(row=r, column=2, value=f"=D{tot_ni_row}/B{b_sa_eps_row}"); style_formula(fc); fc.number_format = NUMBER2
max_sh_row = r; r += 1
ws.cell(row=r, column=1, value="Max new shares B can issue (m)")
fc = ws.cell(row=r, column=2, value=f"=B{max_sh_row}-B{sh_row}"); style_formula(fc); fc.number_format = NUMBER2
max_new_row = r; r += 1
ws.cell(row=r, column=1, value="Max exchange ratio for EPS accretion at Year 2 — answer (e-iii)")
fc = ws.cell(row=r, column=2, value=f"=B{max_new_row}/C{sh_row}"); style_answer(fc); fc.number_format = RATIO
r += 2
ws.cell(row=r, column=1, value=(
    "Sanity check: At ER ≈ 1.33, B issues ~106 new shares, total shares ≈ 206. Year 2 NI = $412.5m → "
    "EPS ≈ $2.00, exactly equal to B's stand-alone EPS. Any ER above this dilutes EPS in Year 2."
)).font = ITALIC
ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
ws.row_dimensions[r].height = 50

# Save
wb.save(OUT)
print(f"Saved: {OUT}")
