"""Składa index.html: rysunki (rys.py) + treść (tresc.py) + wideo (wideo.json) + menu."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import rys
from tresc import ROZDZIALY, PD2

CSS = """body{margin:0;font:17px/1.6 -apple-system,system-ui,sans-serif;background:#f4f3ef;color:#1b1b1b;-webkit-text-size-adjust:100%}
header{background:#1f4e3d;color:#fff;padding:16px 64px 16px 16px}header h1{margin:0;font-size:22px}header p{margin:4px 0 0;opacity:.85;font-size:14px}
main{max-width:760px;margin:0 auto;padding:8px 10px 60px}
a{color:#1f4e3d}nav ol{padding-left:22px}nav li{margin:4px 0}
section{background:#fff;border-radius:12px;padding:12px 12px 8px;margin:16px 0;box-shadow:0 1px 3px #0002}
h2{font-size:21px;margin:4px 0 8px;color:#1f4e3d;line-height:1.3}h3{font-size:17px;margin:18px 0 6px;border-bottom:2px solid #1f4e3d22;padding-bottom:2px}
img{width:100%;height:auto;background:#fff;display:block}
.zap{background:#eef5f0;border-left:5px solid #1f4e3d;padding:8px 12px;border-radius:6px;margin:10px 0}.zap ol,.zap ul{margin:4px 0;padding-left:20px}
.krok{margin:14px -6px 18px;padding:0}.krok figcaption{font-size:16px;margin:0 6px 6px;padding:6px 10px;background:#f7f7f4;border-radius:6px}
.krok figcaption b{color:#1f4e3d}.krok img{border:1px solid #ddd;border-radius:6px}
.calosc figcaption b{color:#c0392b}
.bl li{margin:6px 0}.top{font-size:15px;margin:14px 0 4px}
.zad{border:1px dashed #1f4e3d;border-radius:8px;padding:8px 10px;margin:8px 0}
details{margin:8px 0}summary{color:#1f4e3d;font-weight:600}
.tab{border-collapse:collapse;width:100%;font-size:15px;margin:6px 0}.tab th,.tab td{border:1px solid #ddd;padding:3px 4px;text-align:center}.tab th{background:#eef5f0}
.mala{font-size:14px;color:#555}
.wid{margin:12px 0}.wid .ram{position:relative;padding-top:56.25%;margin-top:6px}.wid iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:8px}
.wid .alt{font-size:14px;margin:4px 0 0}"""


def wideo(w):
    if not w or w.get("blad"):
        return ""
    h = [f'<div class="wid">🎬 Z zajęć: {w["tytul"]} ({w["min"]:.0f} min)<div class="ram"><iframe src="https://drive.google.com/file/d/{w["drive_id"]}/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy"></iframe></div>'
         f'<p class="alt"><a href="https://drive.google.com/file/d/{w["drive_id"]}/view" target="_blank" rel="noopener">Nie gra? Otwórz w Google Drive ↗</a></p></div>']
    if w.get("yt_id"):
        h.append(f'<div class="wid">▶️ Inaczej wytłumaczone: {w["yt_tytul"]} ({w["yt_kanal"]})<div class="ram"><iframe src="https://www.youtube-nocookie.com/embed/{w["yt_id"]}" allow="fullscreen" allowfullscreen loading="lazy"></iframe></div></div>')
    return "".join(h)


def sekcja(r, wid):
    h = [f'<section id="{r["id"]}"><h2>{r["tytul"]}</h2>']
    h.append(f'<h3>Problem</h3><p>{r["problem"]}</p>')
    h.append(f'<h3>Teoria w pigułce</h3>{r["teoria"]}')
    if r.get("teoria_rys"):
        plik, podpis = r["teoria_rys"]
        h.append(f'<figure class="krok"><figcaption>{podpis}</figcaption><img src="rys/{plik}" alt="{podpis}"></figure>')
    h.append(f'<div class="zap"><b>Zapamiętaj</b>{r["zapamietaj"]}</div>')
    h.append(f'<h3>Przykład krok po kroku</h3><p>{r["przyklad"]}</p>')
    for i, (plik, podpis) in enumerate(r["kroki"]):
        kl = "krok calosc" if "calosc" in plik else "krok"
        h.append(f'<figure class="{kl}"><figcaption>{podpis}</figcaption><img src="rys/{plik}" alt="krok {i}" loading="lazy"></figure>')
    h.append(r.get("po_krokach", ""))
    h.append('<h3>Typowe błędy</h3><ul class="bl">' + "".join(f"<li>{b}</li>" for b in r["bledy"]) + '</ul>')
    tresc, odp = r["zadanie"]
    h.append(f'<h3>Zadanie dla Ciebie</h3><div class="zad">{tresc}<details><summary>Odpowiedź</summary>{odp}</details></div>')
    v = wideo(wid.get(r["wideo"]))
    if v:
        h.append(f'<h3>Wideo</h3>{v}')
    h.append('<p class="top"><a href="#spis">↑ spis treści</a></p></section>')
    return "".join(h)


def main():
    rys.buduj()
    wid = json.load(open(os.path.join(ROOT, "gen", "wideo.json")))
    spis = '<section id="spis"><h2>Spis treści</h2><nav><ol>' + "".join(
        f'<li><a href="#{r["id"]}">{r["tytul"].split(". ", 1)[1]}</a></li>' for r in ROZDZIALY) + \
        '</ol></nav><p class="mala">Zaliczenie ćwiczeń: 6 prac domowych po 6 pkt, zalicza 18 z 36. Kolokwium w sesji: 26 pkt (10 ABCD, 3 problemowe, 3 obliczeniowe), zalicza 50%.</p></section>'
    menu = open(os.path.join(ROOT, "gen", "menu.html")).read()
    html = ('<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Chemia — nauka</title><style>{CSS}</style></head><body>'
            '<header><h1>Chemia</h1><p>Semestr 1, dr Jaworska · wykłady 1–3 i ćwiczenia 1–2</p></header><main>'
            + spis + PD2 + "".join(sekcja(r, wid) for r in ROZDZIALY) + '</main>' + menu + '</body></html>')
    open(os.path.join(ROOT, "index.html"), "w").write(html)
    print("index.html", len(html))


if __name__ == "__main__":
    main()
