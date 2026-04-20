"""Independent verification of the make-up exam solution math."""

print("=" * 70)
print("FNCE2510 Exam II Make-Up Spring 2026 — Solution Verification")
print("=" * 70)

# ============ Q1-Q4 ============
print("\n--- Q1 ---")
print("Answer: [B] (regulatory investigation impairing core business)")

print("\n--- Q3 ---")
ra_target = 0.15  # target unlevered = target r_E (no debt)
op_inc = 75
max_pay = op_inc / ra_target
print(f"Max value to pay = ${max_pay:.2f}m → answer [A] $500.0m")
# Distractors:
acq_re = 0.12; acq_rd = 0.08; acq_dv = 0.40
print(f"  [B] = {op_inc/acq_re:.2f}m (uses acq r_E) — wrong")
print(f"  [C] = {op_inc/(acq_re*(1-acq_dv)+acq_rd*acq_dv):.2f}m (uses acq pretax WACC) — wrong")
print(f"  [D] = {op_inc/0.10:.2f}m — wrong")

print("\n--- Q4 ---")
print("Answer: [A] (within $20-25, ER fixed)")

# ============ Q5 ============
print("\n--- Q5 ---")
A_px, T_px = 80.0, 20.0
A_sh, T_sh = 150, 200
A_nd, T_nd = 3000, 1500
A_eb, T_eb = 1500, 800

A_mcap = A_px*A_sh; T_mcap = T_px*T_sh
A_fv = A_mcap + A_nd; T_fv = T_mcap + T_nd
comb_fv = A_fv + T_fv
comb_eq = A_mcap + T_mcap
print(f"Combined firm value: ${comb_fv:,.0f}m")
print(f"Combined equity value: ${comb_eq:,.0f}m")

A_eb_pct = A_eb / (A_eb + T_eb)
T_eb_pct = T_eb / (A_eb + T_eb)
print(f"% EBITDA Acquirer: {A_eb_pct:.4%}")
print(f"% EBITDA Target:   {T_eb_pct:.4%}")

A_ebfv = comb_fv * A_eb_pct
A_eq_imp = A_ebfv - A_nd
A_own = A_eq_imp / comb_eq
print(f"Acq firm value (EBITDA-based): ${A_ebfv:,.2f}m")
print(f"Implied A equity value: ${A_eq_imp:,.2f}m")
print(f"Acquirer ownership: {A_own:.4%}")

proforma = A_sh / A_own
new_sh_T = proforma - A_sh
imp_er = new_sh_T / T_sh
nat_er = T_px / A_px
print(f"Pro forma shares: {proforma:.2f}m")
print(f"New shares to T: {new_sh_T:.2f}m")
print(f"Implied ER (EBITDA-based): {imp_er:.4f}")
print(f"Natural ER (price-based):  {nat_er:.4f}")
print(f"Comparison: implied {'>' if imp_er > nat_er else '<='} natural")

# ============ Q6 ============
print("\n--- Q6 ---")
A_eps, B_eps = 3.00, 2.00
A_sh, B_sh = 25, 8
A_px, B_px = 36.0, 20.0
prem = 0.30; syn = 80

# (a) no premium, no synergies
ER_a = B_px / A_px
new_a = ER_a * B_sh
tot_sh_a = A_sh + new_a
tot_earn = A_eps*A_sh + B_eps*B_sh
tot_val = A_px*A_sh + B_px*B_sh
EPS_a = tot_earn / tot_sh_a
PX_a = tot_val / tot_sh_a
PE_a = PX_a / EPS_a
print(f"(a) ER={ER_a:.4f}, new={new_a:.2f}, total shares={tot_sh_a:.2f}m")
print(f"(a) Post-merger EPS=${EPS_a:.4f}, Price=${PX_a:.2f}, P/E={PE_a:.2f}")

# (b)–(e) with premium and synergies
B_offer = B_px * (1+prem)
ER_b = B_offer / A_px
new_b = ER_b * B_sh
tot_sh_b = A_sh + new_b
EPS_b = tot_earn / tot_sh_b
print(f"(b) Offer price=${B_offer:.2f}, ER={ER_b:.4f}, new={new_b:.4f}, total={tot_sh_b:.4f}")
print(f"(b) Post-merger EPS=${EPS_b:.4f}")

comb_val = tot_val + syn
PX_post = comb_val / tot_sh_b
B_post_val = ER_b * PX_post
B_chg = B_post_val/B_px - 1
print(f"(c) Combined value=${comb_val}, Post price=${PX_post:.4f}")
print(f"(c) B value per old B share=${B_post_val:.4f}, change={B_chg:.4%}")

A_post_px = PX_post  # same as combined post-merger price
A_chg = A_post_px/A_px - 1
print(f"(d) A post price=${A_post_px:.4f}, change={A_chg:.4%}")

print(f"(e) EPS verdict: {'Accretive' if EPS_b>A_eps else 'Dilutive'} (post={EPS_b:.4f} vs pre={A_eps})")
print(f"(e) Welfare:     {'Better off' if A_post_px>A_px else 'Worse off'} (post=${A_post_px:.4f} vs pre=${A_px})")

# ============ Q7 ============
print("\n--- Q7 ---")
B_sh, S_sh = 100, 80
B_px, S_px = 30.0, 25.0
ra_B, ra_S = 0.09, 0.14
cs2, cs3, g, oc, tx = 150, 150, 0.02, 250, 0.25

# After-tax synergy CFs
at_y0 = -oc * (1-tx)
at_y1 = 0
at_y2 = cs2 * (1-tx)
at_y3 = cs3 * (1-tx)
TV_y3 = (cs3*(1+g))*(1-tx)/(ra_S - g)
print(f"After-tax CFs: Y0={at_y0}, Y1={at_y1}, Y2={at_y2}, Y3={at_y3}")
print(f"TV at year 3: ${TV_y3:.4f}m")

# PV of synergies (using S's r_a, year 0 value)
# NPV(rate, y1, y2, y3+TV) + y0
total_y3 = at_y3 + TV_y3
def npv(rate, cfs):
    return sum(cf / (1+rate)**(i+1) for i, cf in enumerate(cfs))
pv_syn = at_y0 + npv(ra_S, [at_y1, at_y2, total_y3])
print(f"PV of synergies: ${pv_syn:.4f}m")

B_mcap = B_sh * B_px
S_mcap = S_sh * S_px
comb_eq = B_mcap + S_mcap + pv_syn
print(f"(a) B Mcap=${B_mcap}, S Mcap=${S_mcap}, Combined equity=${comb_eq:.4f}m")

# (b) ER=1
ER = 1.0
new_B = ER * S_sh
tot_sh = B_sh + new_B
B_own = B_sh / tot_sh
S_own = new_B / tot_sh
offer_val = new_B * B_px
prem_imp = offer_val / S_mcap - 1
print(f"(b) New shares={new_B}, total={tot_sh}, B own={B_own:.4%}, S own={S_own:.4%}")
print(f"(b) Offer value=${offer_val}, implied premium={prem_imp:.4%}")

# (c) S synergy share (stock)
S_pay = S_own * comb_eq
S_gain = S_pay - S_mcap
S_share = S_gain / pv_syn
print(f"(c) S payoff=${S_pay:.4f}, gain=${S_gain:.4f}, share={S_share:.4%}")

# (d) all-cash
cash = S_mcap * (1+prem_imp)
B_post = comb_eq - cash
B_post_px = B_post / B_sh
B_chg = B_post_px / B_px - 1
S_gain_cash = cash - S_mcap
S_share_cash = S_gain_cash / pv_syn
print(f"(d) Cash=${cash:.4f}, B post equity=${B_post:.4f}, B post price=${B_post_px:.4f} (chg {B_chg:.4%})")
print(f"(d) S gain in cash=${S_gain_cash:.4f}, share={S_share_cash:.4%}")

# (e) NI analysis
B_ni = 200; S_ni = 100
ni_y = []
syn_at = [at_y0, at_y1, at_y2, at_y3]
for j in range(4):
    ni_y.append(B_ni + S_ni + syn_at[j])
print(f"(e-i) Total NI by year: Y0={ni_y[0]}, Y1={ni_y[1]}, Y2={ni_y[2]}, Y3={ni_y[3]}")

B_sa_eps = B_ni / B_sh
print(f"      B stand-alone EPS = ${B_sa_eps:.4f}")
pf_eps = [n / tot_sh for n in ni_y]
print(f"      Pro forma EPS by year: {[f'{e:.4f}' for e in pf_eps]}")
acc_year = next((j for j, e in enumerate(pf_eps) if e > B_sa_eps), None)
print(f"(e-ii) First accretive year: {acc_year}")

# (e-iii) Max ER at year 2
max_total = ni_y[2] / B_sa_eps
max_new = max_total - B_sh
max_ER = max_new / S_sh
print(f"(e-iii) At Y2: max total shares={max_total:.4f}, max new={max_new:.4f}, max ER={max_ER:.4f}")

print("\n" + "=" * 70)
print("Verification complete.")
print("=" * 70)
