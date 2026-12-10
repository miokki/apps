"""Samokontrola: przelicza model.xlsx w LibreOffice (headless) i porównuje z symulacją Pythona.

Użycie: .venv/bin/python -I src/weryfikuj_model.py raport/model.xlsx KATALOG_TYMCZASOWY
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from openpyxl import load_workbook  # noqa: E402
import model_finansowy as mf  # noqa: E402

src, tmp = sys.argv[1], sys.argv[2]
os.makedirs(tmp, exist_ok=True)
subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx", "--outdir", tmp, src],
               check=True, capture_output=True)
wb = load_workbook(os.path.join(tmp, os.path.basename(src)), data_only=True)
bad = 0
for si, sc in enumerate(mf.scenario_dicts()):
    sim = mf.simulate(sc)
    ws = wb[mf.SCEN[si][:12]]
    for r, label in enumerate(mf.ROWS, start=2):
        for m in range(12):
            v = ws.cell(row=r, column=m + 2).value
            e = sim[m][r - 2]
            if v is None or abs(float(v) - float(e)) > 1e-6 * max(1, abs(e)):
                bad += 1
                if bad < 10:
                    print("ROZBIEŻNOŚĆ", mf.SCEN[si], label, m + 1, v, e)
sm = wb["Podsumowanie"]
for row in sm.iter_rows(min_row=1, max_row=sm.max_row, values_only=True):
    if row[0]:
        print(" | ".join(f"{x:,.2f}" if isinstance(x, (int, float)) else str(x) for x in row if x is not None))
print("ROZBIEŻNOŚCI:", bad)
sys.exit(1 if bad else 0)
