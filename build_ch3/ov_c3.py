"""Ch3 overlay: what other countries are doing (US, China, Taiwan, South Korea)."""
import sys, math
sys.path.insert(0, '/home/claude/build'); sys.path.insert(0, '/home/claude/build_c1'); sys.path.insert(0, '/home/claude/build_c2'); sys.path.insert(0, '/home/claude/build_c3')
from PIL import Image
from ov import (W, H, FPS, ACC, WHITE, GRAY, GREEN, RED, clamp, prog, eo, eio, back, win, paste, T, draw_text, line, pill)
from ov3 import Card, blank
from ov_c1 import dt, lower, two, panel, bar_row, rrect, SLATE, CX
from ov_c2 import pl, cnt, popf, bigtxt
from cfg_c3 import V, OFF, TOTAL
N = '/home/claude/newch3/'

def title_card(cv, t):
    a = min(prog(t, 0.05, 0.4), 1 - prog(t, 1.1, 1.48))
    if a <= 0: return
    sl = (1 - eo(prog(t, 0.05, 0.6))) * 14
    dt(cv, 'CHAPTER 3', 'SemiBold', 30, ACC, W / 2, 264 + sl, a, sp=12)
    dt(cv, 'HOW NATIONS BUILD', 'ExtraBold', 112, WHITE, W / 2, 372 + sl, a)
    dt(cv, 'TECHNOLOGICAL POWER', 'ExtraBold', 112, WHITE, W / 2, 500 + sl, a)
    lw = 760 * eo(prog(t, 0.2, 0.75))
    if lw > 1: rrect(cv, (W / 2 - lw / 2, 590, W / 2 + lw / 2, 596), 2, fill=ACC, a=a)
    dt(cv, 'US  ·  CHINA  ·  TAIWAN  ·  SOUTH KOREA', 'SemiBold', 34, GRAY, W / 2, 645 + sl, a * eo(prog(t, 0.35, 0.8)), sp=8)

def s_open(cv, t, A):
    two(cv, t, 0.1, 5.9, 'ONE QUESTION', 'WHO GOT SO FAR AHEAD?', 440, 600, 118, d2=1.1)
    two(cv, t, 6.1, 9.6, 'THE ANSWER STARTS WITH', 'THE UNITED STATES', 440, 600, 108, d2=1.9)

def s_us_anthropic(cv, t, A):
    A['rr'].draw(cv, t, V(9.9), V(16.6))
    panel(cv, t, V(12.6), V(16.6), V(13.9), V(15.2), 'ANNUALIZED REVENUE RUN RATE', lambda p: f'${81 * p:.0f}B', ['AS OF 31 OCT 2026'], 'U.S. SEC  ·  FORM S-1/A', size=190, y_big=330)
    A['ag'].draw(cv, t, V(16.7), V(24.0))
    panel(cv, t, V(18.6), V(24.0), V(19.7), V(20.9), 'AI AGENTS ON INTERNAL PLATFORM', lambda p: f'{30000 * p:,.0f}', ['RESEARCH & ENGINEERING  ·  AUG 2026'], 'ANTHROPIC', size=190, y_big=330)
    two(cv, t, 24.1, 26.5, 'BUT THIS SPEED', 'HAS A PRICE', 470, 620, 124, d2=1.2)

def s_us_cost(cv, t, A):
    A['loss'].draw(cv, t, V(26.7), V(32.1))
    panel(cv, t, V(28.6), V(32.1), V(29.7), V(31.0), 'OPERATING LOSS  ·  2025', lambda p: f'${8.06 * p:.2f}B', ['UP FROM $2.98B IN 2024'], 'U.S. SEC  ·  FORM S-1', size=190, y_big=330)
    A['comp'].draw(cv, t, V(32.2), V(39.4))
    panel(cv, t, V(35.0), V(39.4), V(36.86), V(38.0), 'COMPUTE COMMITMENTS', lambda p: f'${900 * p:.0f}B', ['COMPUTE & INFRASTRUCTURE  ·  BY 30 SEPT 2026'], 'U.S. SEC  ·  FORM S-1/A', size=190, y_big=330)
    two(cv, t, 39.6, 45.3, 'NOT JUST A BIG INVESTMENT', 'A FINANCIAL RESPONSIBILITY', 440, 580, 100, d2=3.5)

def s_eco(cv, t, A):
    two(cv, t, 45.5, 51.6, "AMERICA'S REAL STRENGTH", 'THE INNOVATION ECOSYSTEM', 330, 460, 104, d2=4.3)
    pl(cv, t, 51.9, 59.4, W / 2, 650, 'UNIVERSITIES: RESEARCH', 44)
    pl(cv, t, 53.78, 59.4, W / 2, 770, 'STARTUPS: IDEAS INTO PRODUCTS', 44)
    pl(cv, t, 56.6, 59.4, W / 2, 890, 'TECH COMPANIES: GLOBAL REACH', 44, ACC, WHITE)

def s_stanford(cv, t, A):
    A['stan'].draw(cv, t, V(59.8), V(77.0))
    t0, t1 = V(64.5), V(77.0)
    if t0 <= t <= t1 + 0.5:
        ga = win(t, t0, t1, 0.35, 0.45)
        dt(cv, 'U.S. vs CHINA  ·  PRIVATE AI INVESTMENT 2024', 'SemiBold', 24, ACC, 1330, 200, ga * eo(prog(t, t0, t0 + 0.5)), sp=4)
        bar_row(cv, t, 330, 1250, 380, 109.1, dict(name='U.S.', val=109.1, a=65.4, g0=65.7, g1=67.4, hl=True), ga, h=70, lab_size=38, val_fmt=lambda v: f'${v:.1f}B')
        bar_row(cv, t, 470, 1250, 380, 109.1, dict(name='CHINA', val=9.3, a=69.1, g0=69.5, g1=70.5, hl=False), ga, h=70, lab_size=38, val_fmt=lambda v: f'${v:.1f}B')
        pl(cv, t, 70.76, 76.9, 1500, 640, 'ABOUT 12x MORE', 46, ACC, WHITE)
        pl(cv, t, 74.72, 76.9, 1500, 770, '40 NOTABLE AI MODELS FROM U.S.', 36)

def s_china(cv, t, A):
    A['cn'].draw(cv, t, V(77.3), V(84.7))
    panel(cv, t, V(79.6), V(84.7), V(80.76), V(82.0), 'CHINA R&D SPENDING  ·  2025', lambda p: f'{2.80 * p:.2f}%', ['OF GDP  ·  RECORD HIGH'], 'NATIONAL BUREAU OF STATISTICS (CHINA)', size=190, y_big=330)
    A['csis'].draw(cv, t, V(84.9), V(95.6))
    for nm, a0, cx, cy in (('DEEPSEEK', 84.8, 1280, 380), ('QWEN', 85.58, 1640, 380), ('KIMI', 86.18, 1280, 500), ('GLM', 86.94, 1640, 500)):
        pl(cv, t, a0, 95.5, cx, cy, nm, 44)
    pl(cv, t, 92.42, 95.5, 1460, 680, 'LOWER COST. POWERFUL TECHNOLOGY.', 38, ACC, WHITE)

def s_taiwan_intro(cv, t, A):
    two(cv, t, 95.8, 100.9, 'THE DEEPEST LESSON', 'TAIWAN & SOUTH KOREA', 440, 590, 112, d2=3.2)

TL = [('1973', 'ITRI FOUNDED', 101.84, 280), ('1976', 'RCA TECH TRANSFER', 104.26, 480), ('1987', 'TSMC FOUNDED', 112.46, 680)]
def s_itri(cv, t, A):
    A['itri'].draw(cv, t, V(101.2), V(117.8))
    t0, t1 = V(101.4), V(117.8)
    if not (t0 <= t <= t1 + 0.5): return
    ga = win(t, t0, t1, 0.35, 0.45)
    lp = eio(prog(t, V(101.8), V(112.9)))
    line(cv, (960, 240), (960, 240 + 520 * lp), GRAY, 4, ga)
    for yr, desc, a0, y in TL:
        p = eo(prog(t, V(a0), V(a0) + 0.45)) * ga
        if p <= 0.01: continue
        s = back(prog(t, V(a0), V(a0) + 0.4))
        rrect(cv, (960 - 14 * s, y - 14 * s, 960 + 14 * s, y + 14 * s), 14, fill=ACC, a=ga)
        dt(cv, yr, 'Black', 84, WHITE, 1010, y - 20, p, 'l')
        dt(cv, desc, 'SemiBold', 32, GRAY, 1012, y + 50, p, 'l', sp=3)
    pl(cv, t, 109.34, 112.3, 1480, 800, '19 ENGINEERS TRAINED IN U.S.', 36, ACC, WHITE)

def s_tsmc(cv, t, A):
    A['tsmc'].draw(cv, t, V(118.0), V(123.8))
    panel(cv, t, V(118.8), V(123.8), V(119.62), V(120.9), "WORLD'S LEADING-EDGE CHIPS", lambda p: f'{90 * p:.0f}%+', ['MANUFACTURED BY TSMC'], 'U.S. DEPARTMENT OF COMMERCE  ·  JAN 2026', size=190, y_big=330)

def s_korea(cv, t, A):
    A['kr'].draw(cv, t, V(124.0), V(139.7))
    panel(cv, t, V(124.8), V(130.7), V(125.16), V(126.0), 'SOUTH KOREA  ·  LONG-TERM PLAN', lambda p: f'{1900 + 81 * p:.0f}', ['SEMICONDUCTOR INDUSTRY'], 'WORLD BANK', size=190, y_big=330)
    pl(cv, t, 131.12, 139.6, 1480, 480, 'PREFERENTIAL LOANS', 42)
    pl(cv, t, 132.36, 139.6, 1480, 590, 'R&D SUBSIDIES', 42)
    pl(cv, t, 133.62, 139.6, 1480, 700, 'RESEARCH INSTITUTIONS', 42)
    pl(cv, t, 135.36, 139.6, 1480, 850, 'SAMSUNG  ·  HYUNDAI', 44, ACC, WHITE)

def s_close(cv, t, A):
    t0, t1 = V(140.0), V(149.6)
    if not (t0 <= t <= t1 + 0.6): return
    ga = win(t, t0, t1, 0.3, 0.6)
    dt(cv, 'NOT JUST COMPANIES', 'Black', 100, WHITE, W / 2, 230, eo(prog(t, t0, t0 + 0.4)) * ga, dy=(1 - eo(prog(t, t0, t0 + 0.4))) * 24)
    a2 = eo(prog(t, V(142.5), V(142.9))) * ga
    dt(cv, 'A COMPLETE ECOSYSTEM', 'Black', 100, ACC, W / 2, 345, a2, dy=(1 - eo(prog(t, V(142.5), V(143.0)))) * 24)
    base, hh, cw = 940, 360, 290
    bl = eo(prog(t, V(142.6), V(143.2)))
    if bl > 0.01: line(cv, (960 - 710 * bl, base + 4), (960 + 710 * bl, base + 4), GRAY, 4, ga)
    cols = (('RESEARCH', 142.94, 450), ('TALENT', 143.6, 790), ('TECHNOLOGY', 144.18, 1130), ('MANUFACTURING', 145.12, 1470))
    for lab, a0, cx in cols:
        gp = eo(prog(t, V(a0), V(a0) + 0.7))
        if gp <= 0.01: continue
        h = hh * gp
        rrect(cv, (cx - cw / 2, base - h, cx + cw / 2, base), 12, fill=SLATE, a=ga)
        rrect(cv, (cx - cw / 2, base - h, cx + cw / 2, base - h + 8), 4, fill=ACC, a=ga)
        if gp > 0.5: dt(cv, lab, 'ExtraBold', 28, WHITE, cx, base - h + 62, ga * clamp((gp - 0.5) * 2))
    bp = eo(prog(t, V(146.52), V(147.2)))
    if bp > 0.01:
        bw = 1420 * bp
        y0 = base - hh - 92
        rrect(cv, (960 - bw / 2, y0, 960 + bw / 2, y0 + 80), 14, fill=ACC, a=ga)
        if bp > 0.7: dt(cv, 'TECHNOLOGICAL POWER', 'Black', 44, WHITE, W / 2, y0 + 40, ga * clamp((bp - 0.7) / 0.3), sp=4)

def load():
    c = lambda f, w: Card(N + f, w)
    return dict(rr=c('headline_anthropic_run_rate_81b.png', 780), ag=c('headline_anthropic_30k_agents.png', 780), loss=c('headline_anthropic_op_loss.png', 780),
                comp=c('headline_anthropic_compute_900b.png', 780), stan=c('headline_stanford_ai_investment.png', 780), cn=c('headline_china_rd_nbs.png', 780),
                csis=c('headline_csis_chinese_ai.png', 780), itri=c('headline_itri_rca_tsmc_nodate.png', 780), tsmc=c('headline_tsmc_90_percent.png', 780),
                kr=c('headline_korea_semiconductor_worldbank.png', 780))

def render(t, A):
    cv = blank()
    title_card(cv, t)
    s_open(cv, t, A); s_us_anthropic(cv, t, A); s_us_cost(cv, t, A); s_eco(cv, t, A); s_stanford(cv, t, A); s_china(cv, t, A)
    s_taiwan_intro(cv, t, A); s_itri(cv, t, A); s_tsmc(cv, t, A); s_korea(cv, t, A); s_close(cv, t, A)
    return cv
