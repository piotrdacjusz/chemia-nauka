"""Rysunki krokowe do podręcznika chemii.
Rysunek = lista warstw. Krok k: warstwy < k szare, warstwa k zielona; krok 0 = dane.
Na końcu „calosc”: wszystkie warstwy na czarno.
"""
import os, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "rys")
os.makedirs(OUT, exist_ok=True)

DS = "#9a9a9a"   # dane
SZ = "#8c8c8c"   # wcześniejsze kroki
AK = "#1e8a4c"   # bieżący krok
CZ = "#111"      # rozwiązanie
W = 360
F = 16


def t(x, y, s, c, size=F, a="middle", w="normal", it=False):
    st = ' font-style="italic"' if it else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-size="{size}" text-anchor="{a}" font-weight="{w}"{st}>{s}</text>'


def ln(x1, y1, x2, y2, c, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}"{d} stroke-linecap="round"/>'


def ci(x, y, r, c, sw=2, fill="none", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{c}" stroke-width="{sw}" fill="{fill}"{d}/>'


def dot(x, y, c, r=3.2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


def rect(x, y, w, h, c, sw=1.5, fill="none", rx=4):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" stroke="{c}" stroke-width="{sw}" fill="{fill}"/>'


def ar(x1, y1, x2, y2, c, sw=2.2, head=9):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    return ln(x1, y1, x2 - 0.6 * head * math.cos(a), y2 - 0.6 * head * math.sin(a), c, sw) + \
        f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>'


def dipol(x1, y1, x2, y2, c):
    """strzałka momentu dipolowego z kreską na początku (+)"""
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a) * 6, math.cos(a) * 6
    bx, by = x1 + 8 * math.cos(a), y1 + 8 * math.sin(a)
    return ar(x1, y1, x2, y2, c, 2) + ln(bx - nx, by - ny, bx + nx, by + ny, c, 2)


def svg(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'font-family="-apple-system,Helvetica,Arial,sans-serif"><rect width="{W}" height="{h}" fill="#fff"/>{body}</svg>')


def zapisz(nazwa, h, warstwy, jedna=False):
    """warstwy: lista funkcji f(kolor) -> str. Zwraca listę plików kroków (ostatni = calosc)."""
    pliki = []
    if jedna:
        open(os.path.join(OUT, nazwa + ".svg"), "w").write(svg(h, "".join(f(CZ) for f in warstwy)))
        return [nazwa + ".svg"]
    for k in range(len(warstwy)):
        body = ""
        for i, f in enumerate(warstwy[:k + 1]):
            body += f(AK if (i == k and k > 0) else (DS if i == 0 else SZ))
        p = f"{nazwa}-k{k}.svg"
        open(os.path.join(OUT, p), "w").write(svg(h, body))
        pliki.append(p)
    p = f"{nazwa}-calosc.svg"
    open(os.path.join(OUT, p), "w").write(svg(h, "".join(f(CZ) for f in warstwy)))
    pliki.append(p)
    return pliki


# ---------- R1: Δχ i typ wiązania (HBr) ----------
def chi_x(v): return 25 + 77 * v          # oś χ 0..4
def d_x(v): return 25 + 90 * v            # oś Δχ 0..3,5


def os_dchi(c, y):
    s = ln(d_x(0), y, d_x(3.5), y, c, 2)
    for v, lab in ((0, "0"), (0.4, "0,4"), (1.7, "1,7"), (3.5, "3,5")):
        s += ln(d_x(v), y - 7, d_x(v), y + 7, c, 2) + t(d_x(v), y + 24, lab, c, 14)
    s += t(d_x(0.2), y - 14, "niespol.", c, 12) + t(d_x(1.05), y - 14, "spolaryzowane", c, 13) + t(d_x(2.5), y - 14, "jonowe", c, 13)
    s += t(W - 4, y - 14, "Δχ", c, 15, "end", it=True)
    return s


def r1_dane(c):
    s = t(18, 30, "H–Br", c, 20, "start", "bold")
    y = 78
    s += ln(chi_x(0), y, chi_x(4), y, c, 2)
    for v in range(5):
        s += ln(chi_x(v), y - 6, chi_x(v), y + 6, c, 2) + t(chi_x(v), y + 22, str(v), c, 14)
    s += t(W - 4, y + 22, "χ", c, 15, "end", it=True)
    return s + os_dchi(c, 178)


def r1_k1(c):
    y = 78
    return (dot(chi_x(2.20), y, c, 5) + t(chi_x(2.20) - 6, y - 12, "H 2,20", c, 14, "end")
            + dot(chi_x(2.96), y, c, 5) + t(chi_x(2.96) + 6, y - 12, "Br 2,96", c, 14, "start"))


def r1_k2(c):
    y = 52
    return (ln(chi_x(2.20), y, chi_x(2.96), y, c, 3) + ln(chi_x(2.20), y - 5, chi_x(2.20), y + 5, c, 2)
            + ln(chi_x(2.96), y - 5, chi_x(2.96), y + 5, c, 2)
            + t(W / 2, 130, "Δχ = 2,96 − 2,20 = 0,76", c, 17, w="bold"))


def r1_k3(c):
    y = 178
    return (dot(d_x(0.76), y, c, 6) + ln(d_x(0.76), y + 8, d_x(0.76), y + 34, c, 2)
            + t(d_x(0.76) + 6, y + 50, "→ kowalencyjne spolaryzowane", c, 15, "start", "bold")
            + t(W / 2, y + 82, "Hδ⁺ — Brδ⁻", c, 20, w="bold"))


def r1_przyklady(c):
    y = 130
    s = os_dchi(c, y)
    pts = [(0.0, "I₂ 0", 30), (0.35, "CH₄ 0,35", 62), (0.76, "HBr 0,76", 30), (2.44, "CaO 2,44", 30), (3.05, "NaF 3,05", 62)]
    for v, lab, yy in pts:
        s += dot(d_x(v), y, c, 5) + ln(d_x(v), y - 6, d_x(v), yy + 4, c, 1.2, "3 3")
        a = "start" if v < 0.5 else ("end" if v > 2.9 else "middle")
        s += t(d_x(v) + (4 if a == "start" else (-4 if a == "end" else 0)), yy, lab, c, 14, a, "bold")
    s += t(18, 196, "Mg — czysty metal: metaliczne", c, 15, "start", "bold")
    return s


# ---------- R2: jony z układu okresowego (CaF₂) ----------
TAB = [["Li", "Be", "B", "C", "N", "O", "F", "Ne"],
       ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"],
       ["K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"]]
GR = ["1", "2", "13", "14", "15", "16", "17", "18"]
LAD = ["+1", "+2", "+3", "", "−3", "−2", "−1", ""]
CX0, CW, CY0, CH = 20, 40, 34, 32


def r2_dane(c):
    s = ""
    for j, g in enumerate(GR):
        s += t(CX0 + CW * j + CW / 2, 26, g, c, 13)
    for i, row in enumerate(TAB):
        for j, el in enumerate(row):
            s += rect(CX0 + CW * j + 1, CY0 + CH * i + 1, CW - 2, CH - 2, c, 1, rx=3) + t(CX0 + CW * j + CW / 2, CY0 + CH * i + 22, el, c, 15)
    return s + t(W / 2, 196, "Ca i F → jony? wzór?", c, 16)


def r2_lad(c):
    y = CY0 + CH * 3 + 22
    return "".join(t(CX0 + CW * j + CW / 2, y, l, c, 15, w="bold") for j, l in enumerate(LAD))


def r2_ca(c):
    return (rect(CX0 + CW * 1 + 1, CY0 + CH * 2 + 1, CW - 2, CH - 2, c, 3, rx=3)
            + t(20, 232, "Ca: grupa 2 → oddaje 2 e⁻ → Ca²⁺", c, 15, "start"))


def r2_f(c):
    return (rect(CX0 + CW * 6 + 1, CY0 + 1, CW - 2, CH - 2, c, 3, rx=3)
            + t(20, 258, "F: grupa 17 → przyjmuje 1 e⁻ → F⁻", c, 15, "start"))


def r2_bil(c):
    return (t(20, 292, "Ca²⁺  F⁻  F⁻", c, 17, "start", "bold")
            + t(20, 318, "(+2) + 2·(−1) = 0", c, 16, "start")
            + t(W - 20, 305, "CaF₂", c, 26, "end", "bold"))


# ---------- R3: PCl₃ — struktura Lewisa, geometria, dipole ----------
LP, LY = 180, 78          # P w strukturze Lewisa
LCL = [(90, 78), (270, 78), (180, 150)]


def para(x, y, kier, c):
    """wolna para elektronowa (dwie kropki) obok punktu x,y w kierunku kier (dx,dy)"""
    dx, dy = kier
    px, py = -dy * 5, dx * 5
    return dot(x + dx * 17 + px, y + dy * 17 + py, c, 2.8) + dot(x + dx * 17 - px, y + dy * 17 - py, c, 2.8)


def r3_dane(c):
    s = t(18, 24, "PCl₃", c, 20, "start", "bold") + t(LP, LY + 7, "P", c, 22, w="bold")
    for x, y in LCL:
        s += t(x, y + 7, "Cl", c, 20, w="bold")
    s += t(W - 10, 24, "P: 5 e⁻ wal.  Cl: 7 e⁻ wal.", c, 13, "end")
    return s


def r3_wiazania(c):
    s = ln(LP - 16, LY, 112, LY, c, 2.5) + ln(LP + 16, LY, 248, LY, c, 2.5) + ln(LP, LY + 14, LP, 130, c, 2.5)
    for (x, y), dirs in zip(LCL, [[(-1, 0), (0, -1), (0, 1)], [(1, 0), (0, -1), (0, 1)], [(0, 1), (-1, 0), (1, 0)]]):
        for d in dirs:
            s += para(x, y, (d[0] * 1.3, d[1] * 1.15), c)
    return s


def r3_wolna(c):
    return para(LP, LY - 4, (0, -1), c) + t(LP + 22, LY - 30, "wolna para", c, 13, "start")


PP = (180, 246)
PB = [(100, 322), (260, 322), (180, 292)]


def r3_geom(c):
    s = t(18, 196, "4 pary → piramida", c, 14, "start")
    s += f'<ellipse cx="{PP[0]}" cy="{PP[1] - 22}" rx="11" ry="17" stroke="{c}" stroke-width="2" fill="none"/>'
    s += dot(PP[0] - 4, PP[1] - 24, c, 2.6) + dot(PP[0] + 4, PP[1] - 24, c, 2.6)
    s += ln(PP[0], PP[1], PB[0][0], PB[0][1], c, 2.5) + ln(PP[0], PP[1], PB[1][0], PB[1][1], c, 2.5)
    s += ln(PP[0], PP[1], PB[2][0], PB[2][1], c, 2, "5 4")
    s += ln(PB[0][0], PB[0][1], PB[1][0], PB[1][1], c, 1, "3 4") + ln(PB[1][0], PB[1][1], PB[2][0], PB[2][1], c, 1, "3 4") + ln(PB[2][0], PB[2][1], PB[0][0], PB[0][1], c, 1, "3 4")
    s += ci(PP[0], PP[1], 13, c, 2, "#fff") + t(PP[0], PP[1] + 6, "P", c, 16, w="bold")
    for x, y in PB:
        s += ci(x, y, 15, c, 2, "#fff") + t(x, y + 5, "Cl", c, 14, w="bold")
    return s


def r3_dipole(c):
    s = t(PP[0] - 22, PP[1] + 2, "δ⁺", c, 15, "end")
    for x, y in PB:
        s += t(x + (-22 if x < 180 else 24), y + 24, "δ⁻", c, 15) if y > 300 else t(x - 26, y + 6, "δ⁻", c, 15)
    for x, y in PB[:2]:
        dx, dy = x - PP[0], y - PP[1]
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        ox, oy = -uy * 16 * (1 if x < 180 else -1), ux * 16 * (1 if x < 180 else -1)
        s += dipol(PP[0] + ux * 20 + ox, PP[1] + uy * 20 + oy, x - ux * 22 + ox, y - uy * 22 + oy, c)
    s += dipol(325, 236, 325, 316, c) + t(335, 282, "μ", c, 18, "start", it=True)
    s += t(W / 2, 362, "dipole się nie znoszą → cząsteczka polarna", c, 15, w="bold")
    return s


# ---------- geometrie (teoria, jeden rysunek) ----------
def at(x, y, s, c, r=13):
    return ci(x, y, r, c, 2, "#fff") + t(x, y + 5, s, c, 13 if len(s) > 1 else 14, w="bold")


def geometrie(c):
    s = ""
    # liniowa CO2
    x0, y0 = 90, 55
    s += ln(x0 - 50, y0, x0 + 50, y0, c, 2) + at(x0 - 50, y0, "O", c) + at(x0, y0, "C", c) + at(x0 + 50, y0, "O", c)
    s += t(x0, 95, "CO₂ liniowa 180°", c, 13)
    # kątowa H2O
    x0, y0 = 270, 36
    s += ln(x0, y0, x0 - 38, y0 + 30, c, 2) + ln(x0, y0, x0 + 38, y0 + 30, c, 2)
    s += at(x0, y0, "O", c) + at(x0 - 38, y0 + 30, "H", c, 11) + at(x0 + 38, y0 + 30, "H", c, 11)
    s += t(x0, 95, "H₂O kątowa 104,5°", c, 13)
    # trygonalna płaska BF3
    x0, y0 = 90, 160
    for a in (90, 210, 330):
        xx, yy = x0 + 40 * math.cos(math.radians(a)), y0 - 40 * math.sin(math.radians(a))
        s += ln(x0, y0, xx, yy, c, 2) + at(xx, yy, "F", c, 11)
    s += at(x0, y0, "B", c) + t(x0, 222, "BF₃ płaska 120°", c, 13)
    # piramida NH3
    x0, y0 = 270, 140
    base = [(x0 - 40, y0 + 45), (x0 + 40, y0 + 45), (x0 + 15, y0 + 25)]
    for i, (xx, yy) in enumerate(base):
        s += ln(x0, y0, xx, yy, c, 2, "4 3" if i == 2 else None)
    s += dot(x0 - 4, y0 - 20, c, 2.6) + dot(x0 + 4, y0 - 20, c, 2.6)
    for xx, yy in base:
        s += at(xx, yy, "H", c, 11)
    s += at(x0, y0, "N", c) + t(x0, 222, "NH₃ piramida 107°", c, 13)
    # tetraedr CH4
    x0, y0 = 180, 285
    pts = [(x0, y0 - 45), (x0 - 45, y0 + 25), (x0 + 45, y0 + 25), (x0 + 42, y0 - 16)]
    for i, (xx, yy) in enumerate(pts):
        s += ln(x0, y0, xx, yy, c, 2, "4 3" if i == 3 else None)
    for xx, yy in pts:
        s += at(xx, yy, "H", c, 11)
    s += at(x0, y0, "C", c) + t(x0, 340, "CH₄ tetraedr 109,5°", c, 13)
    return s


# ---------- R4: wiązanie wodorowe ----------
def woda(x, y, kat, c):
    """O w x,y; dwa H pod kątem 104,5° symetrycznie wokół kierunku kat (stopnie)"""
    s = ""
    hs = []
    for d in (-52.25, 52.25):
        a = math.radians(kat + d)
        hx, hy = x + 42 * math.cos(a), y + 42 * math.sin(a)
        s += ln(x, y, hx, hy, c, 2.5)
        hs.append((hx, hy))
    s += at(x, y, "O", c, 15)
    for hx, hy in hs:
        s += at(hx, hy, "H", c, 11)
    return s, hs


O1, O2 = (80, 100), (215, 133)


def r4_dane(c):
    return woda(*O1, 0, c)[0] + woda(*O2, 0, c)[0]


def r4_delta(c):
    _, h1 = woda(*O1, 0, c)
    _, h2 = woda(*O2, 0, c)
    s = t(O1[0] - 20, O1[1] + 5, "δ⁻", c, 15, "end") + t(O2[0] - 8, O2[1] + 34, "δ⁻", c, 15, "end")
    for hx, hy in h1 + h2:
        s += t(hx + 6, hy - 14, "δ⁺", c, 14, "start")
    return s


def r4_wod(c):
    _, h1 = woda(*O1, 0, c)
    hx, hy = max(h1, key=lambda p: p[1])
    return (ln(hx + 12, hy, O2[0] - 16, O2[1], c, 2.5, "3 5")
            + t(W / 2, 206, "H···O — wiązanie wodorowe", c, 16, w="bold"))


# ---------- R5: budowa atomu, Al³⁺ ----------
def nuklid(x, y, A, Z, sym, lad, c, size=54):
    s = t(x, y, sym, c, size, "start", "bold")
    s += t(x - 4, y - size * 0.62, str(A), c, size * 0.42, "end") + t(x - 4, y + 4, str(Z), c, size * 0.42, "end")
    if lad:
        s += t(x + size * 0.62 * len(sym) + 2, y - size * 0.62, lad, c, size * 0.42, "start")
    return s


def r5_dane(c):
    return nuklid(150, 92, 27, 13, "Al", "3+", c) + t(18, 26, "glin", c, 15, "start")


def r5_p(c):
    return rect(112, 76, 38, 28, c, 2.5) + t(18, 162, "p = Z = 13", c, 18, "start", "bold")


def r5_n(c):
    return rect(112, 39, 38, 28, c, 2.5) + t(18, 196, "n = A − Z = 27 − 13 = 14", c, 18, "start", "bold")


def r5_e(c):
    return rect(214, 39, 34, 28, c, 2.5) + t(18, 230, "e = 13 − 3 = 10", c, 18, "start", "bold") + t(18, 254, "3+ = oddał 3 elektrony", c, 14, "start")


# ---------- R6: konfiguracja elektronowa siarki ----------
KX, KY, KR = 120, 130, (38, 66, 94)


def elektrony(n, r, c, off=0):
    return "".join(dot(KX + r * math.cos(2 * math.pi * i / n + off), KY + r * math.sin(2 * math.pi * i / n + off), c, 4.5) for i in range(n))


def r6_dane(c):
    s = ci(KX, KY, 16, c, 2) + t(KX, KY + 5, "+16", c, 13, w="bold")
    for r in KR:
        s += ci(KX, KY, r, c, 1.2, dash="4 4")
    return s + t(18, 22, "S, Z = 16", c, 16, "start", "bold")


def r6_k(c):
    return elektrony(2, KR[0], c, math.pi / 2) + t(250, 80, "K: 2", c, 17, "start", "bold")


def r6_l(c):
    return elektrony(8, KR[1], c, math.pi / 8) + t(250, 120, "L: 8", c, 17, "start", "bold")


def r6_m(c):
    return elektrony(6, KR[2], c, math.pi / 6) + t(250, 160, "M: 6", c, 17, "start", "bold") + t(250, 186, "6 e⁻ wal.", c, 14, "start")


def r6_pod(c):
    s = t(18, 262, "1s² 2s² 2p⁶ 3s² 3p⁴", c, 19, "start", "bold")
    x0, y0 = 120, 285
    s += t(x0 - 12, y0 + 25, "3p", c, 15, "end")
    for i, st in enumerate(["↑↓", "↑", "↑"]):
        s += rect(x0 + 40 * i, y0, 40, 36, c, 1.8, rx=2) + t(x0 + 40 * i + 20, y0 + 26, st, c, 19, w="bold")
    s += t(18, y0 + 62, "reguła Hunda: najpierw po jednym w każdej kratce", c, 13, "start")
    return s


# ---------- R7: trendy w układzie okresowym ----------
def komorki():
    k = []
    for r in range(7):
        for g in range(18):
            if r == 0 and g not in (0, 17): continue
            if r in (1, 2) and 2 <= g <= 11: continue
            k.append((r, g))
    return k


UX, UY, UC = 18, 46, 18


def r7_dane(c):
    s = ""
    for r, g in komorki():
        s += rect(UX + g * UC, UY + r * UC, UC - 2, UC - 2, c, 1, rx=1)
    return s


def r7_eu(c):
    return (ar(UX + 40, 30, UX + 300, 30, c, 2.5) + t(UX + 170, 22, "elektroujemność rośnie", c, 14)
            + ar(UX + 18 * UC + 8, UY + 120, UX + 18 * UC + 8, UY + 4, c, 2.5)
            + rect(UX + 16 * UC - 1, UY + UC - 1, UC, UC, c, 3, rx=1) + t(UX + 16 * UC + 8, UY + 7 * UC + 24, "F — max", c, 14, "middle", "bold"))


def r7_prom(c):
    y = UY + 7 * UC + 52
    return (ar(UX + 300, y, UX + 40, y, c, 2.5) + t(UX + 170, y + 20, "promień i metaliczność rosną", c, 14)
            + ar(UX - 8, UY + 4, UX - 8, UY + 120, c, 2.5))


# ---------- R8: bilansowanie spalania propanu ----------
EQ_Y = 60


def r8_dane(c):
    s = t(48, EQ_Y, "C₃H₈ +", c, 20, "start") + t(146, EQ_Y, "O₂ →", c, 20, "start")
    s += t(222, EQ_Y, "CO₂ +", c, 20, "start") + t(300, EQ_Y, "H₂O", c, 20, "start")
    s += t(90, 110, "lewa", c, 14) + t(250, 110, "prawa", c, 14)
    for i, el in enumerate(["C", "H", "O"]):
        s += t(18, 140 + 30 * i, el, c, 16, "start", "bold")
    return s + t(90, 140, "3", c, 16) + t(90, 170, "8", c, 16)


def r8_c(c):
    return t(220, EQ_Y, "3", c, 20, "end", "bold") + t(250, 140, "3 · 1 = 3", c, 16)


def r8_h(c):
    return t(298, EQ_Y, "4", c, 20, "end", "bold") + t(250, 170, "4 · 2 = 8", c, 16)


def r8_o(c):
    return (t(250, 200, "3·2 + 4·1 = 10", c, 16) + t(144, EQ_Y, "5", c, 20, "end", "bold")
            + t(90, 200, "5 · 2 = 10", c, 16))


def r8_wynik(c):
    return t(W / 2, 250, "C₃H₈ + 5O₂ → 3CO₂ + 4H₂O", c, 19, w="bold")


# ---------- R9: mol — prażenie wapienia ----------
def r9_dane(c):
    return (t(W / 2, 30, "CaCO₃ → CaO + CO₂", c, 20, w="bold")
            + t(W / 2, 58, "m(CaCO₃) = 50 g,  V(CO₂) = ?  (w. n.)", c, 15))


def blok(y, s1, c):
    return rect(14, y, W - 28, 44, c, 1.8, rx=8) + t(W / 2, y + 28, s1, c, 16, w="bold") + ar(W / 2, y - 18, W / 2, y - 2, c, 2)


def r9_M(c): return blok(90, "M = 40 + 12 + 3·16 = 100 g/mol", c)
def r9_n(c): return blok(156, "n = m / M = 50 / 100 = 0,5 mol", c)
def r9_s(c): return blok(222, "1 mol CaCO₃ → 1 mol CO₂: 0,5 mol", c)
def r9_V(c): return blok(288, "V = n · Vₘ = 0,5 · 22,4 = 11,2 dm³", c)


def buduj():
    R = {}
    R["r1"] = zapisz("r1", 290, [r1_dane, r1_k1, r1_k2, r1_k3])
    R["r1p"] = zapisz("r1-przyklady", 210, [r1_przyklady], jedna=True)
    R["r2"] = zapisz("r2", 336, [r2_dane, r2_lad, r2_ca, r2_f, r2_bil])
    R["r3"] = zapisz("r3", 375, [r3_dane, r3_wiazania, r3_wolna, r3_geom, r3_dipole])
    R["geo"] = zapisz("geometrie", 350, [geometrie], jedna=True)
    R["r4"] = zapisz("r4", 220, [r4_dane, r4_delta, r4_wod])
    R["r5"] = zapisz("r5", 270, [r5_dane, r5_p, r5_n, r5_e])
    R["r6"] = zapisz("r6", 360, [r6_dane, r6_k, r6_l, r6_m, r6_pod])
    R["r7"] = zapisz("r7", 250, [r7_dane, r7_eu, r7_prom])
    R["r8"] = zapisz("r8", 270, [r8_dane, r8_c, r8_h, r8_o, r8_wynik])
    R["r9"] = zapisz("r9", 345, [r9_dane, r9_M, r9_n, r9_s, r9_V])
    # nuklid do zadania z rozdziału o atomie
    open(os.path.join(OUT, "z5-br.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 90" width="200" height="90" font-family="-apple-system,Helvetica,Arial,sans-serif"><rect width="200" height="90" fill="#fff"/>'
        + nuklid(70, 70, 80, 35, "Br", "−", CZ, 46) + "</svg>")
    return R


if __name__ == "__main__":
    print(buduj())
