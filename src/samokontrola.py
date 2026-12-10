"""Etap 6: samokontrola. Sprawdza filmy (ffprobe), model (LibreOffice vs Python),
zgodność liczb w RAPORT.md z symulacją i uzupełnia znaczniki {{...}} w raporcie.
Użycie: python -I src/samokontrola.py <katalog_projektu> <katalog_tymczasowy> <plik_linkcheck>"""
import json, os, re, subprocess, sys

root, tmp, linkfile = sys.argv[1:4]
sys.path.insert(0, os.path.join(root, "src"))
import model_finansowy as M

rep_path = os.path.join(root, "raport", "RAPORT.md")
rep = open(rep_path, encoding="utf-8").read()
lines, ok = [], True

# 1. filmy
vals = {}
for key, d in (("GW", "gwiazda_betlejemska"), ("MK", "sw_mikolaj")):
    f = os.path.join(root, "raport", "proby", d, "film.mp4")
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f],
                                   capture_output=True, text=True, check=True).stdout)
    v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    dur = float(pr["format"]["duration"])
    # pełne zdekodowanie = test odtwarzalności
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "null", "-"], capture_output=True, text=True)
    t = json.load(open(os.path.join(root, "raport", "proby", d, "timing.json")))
    good = v["width"] == 1080 and v["height"] == 1920 and a and dec.returncode == 0 and not dec.stderr.strip()
    ok &= bool(good)
    vals[key + "_DUR"] = f"{dur:.1f}".replace(".", ",")
    vals[key + "_WALL"] = f"{t['total_wall_s']:.0f}"
    vals[key + "_RTF"] = f"{t['total_wall_s'] / dur:.1f}".replace(".", ",")
    lines.append(f"| Film `{d}` | {v['codec_name']} {v['width']}×{v['height']} {v['r_frame_rate']}, audio {a[0]['codec_name'] if a else 'BRAK'}, "
                 f"{dur:.2f} s, pełne dekodowanie bez błędów: {'TAK' if dec.returncode == 0 and not dec.stderr.strip() else 'NIE'} | {'OK' if good else 'BŁĄD'} |")

# 2. model: przeliczenie w LibreOffice vs Python
r = subprocess.run([sys.executable, "-I", os.path.join(root, "src", "weryfikuj_model.py"),
                    os.path.join(root, "raport", "model.xlsx"), tmp], capture_output=True, text=True)
mm = re.search(r"ROZBIEŻNOŚCI: (\d+)", r.stdout)
good = r.returncode == 0 and mm and mm.group(1) == "0"
ok &= bool(good)
lines.append(f"| Model `model.xlsx` | formuły przeliczone w LibreOffice i porównane z niezależną symulacją: rozbieżności {mm.group(1) if mm else '?'} | {'OK' if good else 'BŁĄD'} |")

# 3. liczby w raporcie = symulacja
def fmt(x):
    s = f"{x:,.2f}".replace(",", " ").replace(".", ",")
    return s
miss = []
for sc in M.scenario_dicts():
    res = M.simulate(sc)
    for val in (sum(x[16] for x in res), sum(x[18] for x in res)):
        s = fmt(val).replace("-", "−")
        if s not in rep:
            miss.append(s)
good = not miss
ok &= good
lines.append(f"| Liczby z tabeli podsumowania (przychód, wynik × 3 scenariusze) | zgodne z symulacją: {'wszystkie' if good else 'BRAK: ' + ', '.join(miss)} | {'OK' if good else 'BŁĄD'} |")

# 4. linki
codes = [l.split(" ", 1) for l in open(linkfile, encoding="utf-8").read().splitlines() if l[:3].isdigit()]
n200 = sum(1 for c, _ in codes if c == "200")
n000 = sum(1 for c, _ in codes if c == "000")
other = [(c, u) for c, u in codes if c not in ("200", "000")]
lines.append(f"| Linki w `zrodla.md` ({len(codes)}) | 200 OK: {n200}; zablokowane przez politykę sieci sesji (nie da się sprawdzić, nie oznacza martwego linku): {n000}; inne: "
             + ("; ".join(f"{c} {u.split('?')[0]}" for c, u in other) or "0") + " | częściowo |")

table = "| Kontrola | Wynik | Status |\n|---|---|---|\n" + "\n".join(lines)
table += ("\n\nInne kontrole ręczne: każda liczba w raporcie ma kod źródła [Z-xx] albo założenia [A-xx] "
          "(wskaźniki zasięgu to założenia [A-24]); usunięto niezweryfikowane zdanie ze scenariusza „Gwiazdy”; poprawiono tor Jowisza w „Dowodzie A” (licznik był 1/3, jest 3/3, zgodnie z lektorem); "
          "poprawiono oznaczenie przepisu (art. 29 nie ma ustępów – wcześniej błędnie „ust. 1”); "
          "kurs USD i art. 2, 29, 34–36 pr. aut. sprawdzone u źródła po zmianie środowiska. "
          "Link `theoardley.com/dl/…` zwraca 403, bo token pobierania wygasł / został usunięty z adresu – plik pobrano wcześniej (SHA-256 w AUDYT.md).")
vals["SAMOKONTROLA"] = table
for k, v in vals.items():
    rep = rep.replace("{{" + k + "}}", v)
left = re.findall(r"\{\{[A-Z_]+\}\}", rep)
open(rep_path, "w", encoding="utf-8").write(rep)
print(table)
print("POZOSTAŁE ZNACZNIKI:", left)
print("WYNIK:", "OK" if ok and not left else "BŁĘDY")
sys.exit(0 if ok and not left else 1)
