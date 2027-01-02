"""v2 agent D: stored-source numbers (KB / books) used on Ch18-Ch21 slides.
Each value is copied from the source named next to it; scripts put them into facts_v2.json so that every
number on a slide comes from a script output. PRIVATE: KB text stays inside trade-data."""
KB = {
    'kb_nifty_lot': (65, 'KB K14 [नियम] SEBI rule: NIFTY lot 65'),
    'kb_itm_1sigma_pct': (16, 'KB K14 Theta: short strike 1σ ⇒ ITM chance ~16%'),
    'kb_itm_1p5sigma_pct': (7, 'KB K14 Theta: 1.5σ ⇒ ~7%'),
    'kb_sigma_1': (1, 'KB K14 Theta: 1σ'),
    'kb_sigma_1p5': (1.5, 'KB K14 Theta: 1.5σ'),
    'kb_touch_mult': (2, 'KB K14 Theta: touch chance ≈ 2×'),
    'kb_target_lo_pct': (60, 'KB A1.4 [Abhi] / K14: target 60–80% premium'),
    'kb_target_hi_pct': (80, 'KB A1.4 [Abhi] / K14: target 60–80% premium'),
    'kb_target_days': (2, 'KB K14 Theta: 60–80% in 2 days realistic'),
    'kb_sebi_lose_lo': (91, 'KB K14 [पुरावा +] SEBI: 91–93% individual F&O traders lose'),
    'kb_sebi_lose_hi': (93, 'KB K14 [पुरावा +] SEBI: 91–93%'),
    'kb_sebi_fy': ('FY22–FY25', 'KB K14 [पुरावा +] SEBI study years'),
    'kb_expiry_elm_pct': (2, 'KB K14 [नियम]: expiry day +2% ELM on short options'),
    'kb_rr_min': (3, 'KB A1.5 / A3.4 [Abhi]: R:R ≥ 1:3 on spot'),
    'kb_sigma_days_den': (365, 'KB K14: expected move 1σ = spot × IV × √(days/365)'),
    'kb_hold_days': (2, 'KB A1 / MP §0: about 2-day hold'),
    'kb_hold_days_hi': (3, 'KB A1.4: 2–3 days'),
}


def put_kb(F, keys=None):
    for k, (v, s) in KB.items():
        if keys is None or k in keys:
            F.put(k, v, s)
