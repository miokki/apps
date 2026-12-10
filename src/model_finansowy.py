"""Model finansowy 12 mies. (3 scenariusze) -> raport/model.xlsx z formułami.

Ta sama logika liczona jest też w Pythonie (funkcja simulate), a skrypt
weryfikuj_model.py porównuje wynik z arkuszem przeliczonym w LibreOffice.

Użycie: .venv/bin/python -I src/model_finansowy.py raport/model.xlsx
"""
import sys

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

SCEN = ["Pesymistyczny", "Bazowy", "Optymistyczny"]
MONTHS = ["gru 26", "sty 27", "lut 27", "mar 27", "kwi 27", "maj 27", "cze 27", "lip 27", "sie 27",
          "wrz 27", "paź 27", "lis 27"]

# (klucz, opis, [pes, baz, opt], źródło / uzasadnienie)
PARAMS = [
    ("kurs_usd", "Kurs USD/PLN", [4.09, 4.09, 4.09],
     "Śr. kurs NBP (tab. A 240/A/NBP/2026, 10.12.2026) = 4,0965; przyjęto 4,09 (Z-10, ZWERYFIKOWANE)"),
    ("spw", "Shorts tygodniowo (szt.)", [2, 3, 4], "ZAŁOŻENIE – wydajność przy etacie (rozdz. 4.3 raportu)"),
    ("long_pm", "Filmy long-form miesięcznie (szt.)", [0.5, 1, 2], "ZAŁOŻENIE"),
    ("long_start", "Miesiąc startu long-form (nr)", [4, 3, 2], "ZAŁOŻENIE"),
    ("sv0", "Śr. wyświetlenia 1 Shorta w mies. 1", [500, 1500, 4000],
     "ZAŁOŻENIE – nowy kanał niszowy; brak danych PL (Z-05/Z-06)"),
    ("sg", "Wzrost śr. wyświetleń Shorta m/m", [0.05, 0.12, 0.20], "ZAŁOŻENIE"),
    ("lv0", "Wyśw. nowego long-form w 1. mies. (mies. 1)", [300, 1000, 3000], "ZAŁOŻENIE"),
    ("lg", "Wzrost wyśw. long-form m/m", [0.05, 0.10, 0.15], "ZAŁOŻENIE"),
    ("ltail", "Ogon: wyśw./mies. każdego starszego long-form", [50, 150, 400], "ZAŁOŻENIE"),
    ("dur", "Śr. czas oglądania long-form (min)", [3, 4, 5], "ZAŁOŻENIE"),
    ("sub_s", "Subskrypcje na 1000 wyśw. Shorts", [1.0, 1.5, 2.0], "ZAŁOŻENIE"),
    ("sub_l", "Subskrypcje na 1000 wyśw. long-form", [5, 8, 10], "ZAŁOŻENIE"),
    ("ypp_subs", "Próg YPP – subskrypcje", [1000, 1000, 1000], "Z-03 (YPP: 1000 subskr.)"),
    ("ypp_hours", "Próg YPP – godziny long-form (12 mies.)", [4000, 4000, 4000],
     "Z-03; UWAGA Z-04: dla nowych kanałów od 1.02.2027 możliwe 8000 h – NIEPEWNE (test wrażliwości w raporcie)"),
    ("rpm_l", "RPM long-form (USD/1000)", [1.0, 1.73, 2.5],
     "Z-05: Dynamoi – RPM PL 1,73 USD (całość YT); pes./opt. = ZAŁOŻENIE"),
    ("rpm_s", "RPM Shorts (USD/1000)", [0.03, 0.05, 0.07], "Z-05/Z-06: 0,03–0,07 USD (Dynamoi PL, AIR)"),
    ("s_thr", "Próg przychodu z Shorts: wyśw. w 90 dni", [10_000_000] * 3,
     "Z-02: od 1.02.2027 – 10 mln kwalifikowanych wyśw. Shorts / 90 dni (blog YouTube 10.08.2026)"),
    ("cl", "Kliknięcia afiliacyjne / 1000 wyśw. long", [2, 4, 6], "ZAŁOŻENIE"),
    ("cs", "Kliknięcia afiliacyjne / 1000 wyśw. Shorts", [0.1, 0.2, 0.4],
     "ZAŁOŻENIE – link w Shortach słabo klikalny"),
    ("conv", "Konwersja kliknięcia na zakup", [0.02, 0.03, 0.04], "ZAŁOŻENIE"),
    ("aov", "Śr. koszyk (zł)", [60, 80, 100], "ZAŁOŻENIE – książka/dewocjonalia"),
    ("comm", "Prowizja afiliacyjna", [0.08, 0.08, 0.10], "Z-08: Izajasz 8% netto; Familis 10%"),
    ("shop_start", "Miesiąc otwarcia sklepu (nr)", [9, 7, 5], "ZAŁOŻENIE"),
    ("shop_ord", "Zamówienia sklepu / 1000 wszystkich wyśw.", [0.01, 0.03, 0.06], "ZAŁOŻENIE"),
    ("shop_mrg", "Marża netto na zamówieniu (zł)", [20, 25, 30], "Z-09: „rzadko > 20–30 zł” na koszulce (NIEPEWNE)"),
    ("h_s", "Godziny na 1 Short (research, tekst, nagranie, montaż)", [4, 3.5, 3],
     "POMIAR + ZAŁOŻENIE (rozdz. 2.4: render 2–3 min; reszta praca autora)"),
    ("h_l", "Godziny na 1 long-form", [14, 12, 10], "ZAŁOŻENIE"),
    ("h_adm", "Godziny/mies. na komentarze, opisy, analitykę", [4, 4, 6], "ZAŁOŻENIE"),
    ("c_month", "Koszty stałe/mies. (zł)", [30, 30, 80], "ZAŁOŻENIE: domena/hosting sklepu; brak licencji – własny pipeline"),
    ("c_once", "Jednorazowo w mies. 1: mikrofon, osłona, słuchawki (zł)", [700, 700, 1200], "ZAŁOŻENIE"),
    ("c_shop", "Jednorazowo przy starcie sklepu: próbki, projekty (zł)", [300, 300, 600], "ZAŁOŻENIE"),
    ("h_val", "Koszt alternatywny godziny (zł)", [150, 150, 150], "ZAŁOŻENIE – nie wchodzi do wyniku pieniężnego"),
]
KEYS = [p[0] for p in PARAMS]

ROWS = ["Nr miesiąca", "Shorts (szt.)", "Śr. wyśw./Short", "Wyśw. Shorts", "Long-form (szt.)",
        "Katalog long-form (przed mies.)", "Wyśw. long-form", "Godz. oglądania long-form",
        "Subskrypcje (narast.)", "Godz. oglądania (narast.)", "YPP aktywny (0/1)", "Wyśw. Shorts 90 dni",
        "Przychód YPP Shorts (zł)", "Przychód YPP long-form (zł)", "Przychód afiliacja (zł)",
        "Marża sklep (zł)", "PRZYCHÓD RAZEM (zł)", "Koszty pieniężne (zł)", "WYNIK (zł)",
        "Wynik narastająco (zł)", "Pierwszy mies. wyniku narast. ≥ 0", "Godziny pracy", "Przychód / godz. (zł)", "Wynik / godz. (zł)"]


def simulate(sc):
    """Logika identyczna z formułami arkusza. sc: słownik parametrów."""
    out = []
    subs = hours_cum = cat = cum = 0.0
    ypp = 0
    be = 0
    sv_hist = []
    for m in range(1, 13):
        ns = round(sc["spw"] * 52 / 12)
        avg = sc["sv0"] * (1 + sc["sg"]) ** (m - 1)
        sv = ns * avg
        nl = sc["long_pm"] if m >= sc["long_start"] else 0
        lv = nl * sc["lv0"] * (1 + sc["lg"]) ** (m - 1) + cat * sc["ltail"]
        wh = lv * sc["dur"] / 60
        ypp_new = 1 if (ypp == 1 or (subs >= sc["ypp_subs"] and hours_cum >= sc["ypp_hours"])) else 0
        ypp = ypp_new
        subs += sv / 1000 * sc["sub_s"] + lv / 1000 * sc["sub_l"]
        hours_cum += wh
        sv_hist.append(sv)
        sv90 = sum(sv_hist[-3:])
        r_s = ypp * (sv / 1000 * sc["rpm_s"] * sc["kurs_usd"] if sv90 >= sc["s_thr"] else 0)
        r_l = ypp * lv / 1000 * sc["rpm_l"] * sc["kurs_usd"]
        r_a = (lv / 1000 * sc["cl"] + sv / 1000 * sc["cs"]) * sc["conv"] * sc["aov"] * sc["comm"]
        r_sh = (sv + lv) / 1000 * sc["shop_ord"] * sc["shop_mrg"] if m >= sc["shop_start"] else 0
        rev = r_s + r_l + r_a + r_sh
        cost = sc["c_month"] + (sc["c_once"] if m == 1 else 0) + (sc["c_shop"] if m == sc["shop_start"] else 0)
        net = rev - cost
        cum += net
        hrs = ns * sc["h_s"] + nl * sc["h_l"] + sc["h_adm"]
        be = be if be else (m if cum >= 0 else 0)
        out.append([m, ns, avg, sv, nl, cat, lv, wh, subs, hours_cum, ypp, sv90, r_s, r_l, r_a, r_sh, rev, cost,
                    net, cum, be, hrs, rev / hrs, net / hrs])
        cat += nl
    return out


def build(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Zalozenia"
    bold = Font(bold=True)
    inp = PatternFill("solid", fgColor="FFF2CC")
    ws.append(["Parametr", "Klucz"] + SCEN + ["Źródło / uzasadnienie (kody Z-xx: raport/zrodla.md)"])
    for c in ws[1]:
        c.font = bold
    prow = {}
    for i, (k, desc, vals, src) in enumerate(PARAMS, start=2):
        ws.append([desc, k] + vals + [src])
        prow[k] = i
        for col in "CDE":
            ws[f"{col}{i}"].fill = inp
    ws.column_dimensions["A"].width = 52
    ws.column_dimensions["F"].width = 110
    for col in "CDE":
        ws.column_dimensions[col].width = 16
    ws.append([])
    ws.append(["Żółte komórki = założenia do edycji; wszystkie arkusze scenariuszy liczą się formułami."])

    scol = {0: "C", 1: "D", 2: "E"}
    for si, name in enumerate(SCEN):
        sh = wb.create_sheet(name[:12])
        col = scol[si]

        def P(k):
            return f"Zalozenia!${col}${prow[k]}"
        sh.append(["Pozycja"] + MONTHS)
        for c in sh[1]:
            c.font = bold
        for r, label in enumerate(ROWS, start=2):
            sh.cell(row=r, column=1, value=label)
        R = {label: i for i, label in enumerate(ROWS, start=2)}
        for m in range(1, 13):
            c = get_column_letter(m + 1)
            p = get_column_letter(m) if m > 1 else None

            def cell(label):
                return f"{c}{R[label]}"

            def prev(label):
                return f"{p}{R[label]}" if p else "0"
            f = {}
            f["Nr miesiąca"] = m
            f["Shorts (szt.)"] = f"=ROUND({P('spw')}*52/12,0)"
            f["Śr. wyśw./Short"] = f"={P('sv0')}*(1+{P('sg')})^({cell('Nr miesiąca')}-1)"
            f["Wyśw. Shorts"] = f"={cell('Shorts (szt.)')}*{cell('Śr. wyśw./Short')}"
            f["Long-form (szt.)"] = f"=IF({cell('Nr miesiąca')}>={P('long_start')},{P('long_pm')},0)"
            f["Katalog long-form (przed mies.)"] = (f"={prev('Katalog long-form (przed mies.)')}+{prev('Long-form (szt.)')}"
                                                    if p else 0)
            f["Wyśw. long-form"] = (f"={cell('Long-form (szt.)')}*{P('lv0')}*(1+{P('lg')})^({cell('Nr miesiąca')}-1)"
                                    f"+{cell('Katalog long-form (przed mies.)')}*{P('ltail')}")
            f["Godz. oglądania long-form"] = f"={cell('Wyśw. long-form')}*{P('dur')}/60"
            f["YPP aktywny (0/1)"] = (f"=IF(OR({prev('YPP aktywny (0/1)')}=1,AND({prev('Subskrypcje (narast.)')}>={P('ypp_subs')},"
                                      f"{prev('Godz. oglądania (narast.)')}>={P('ypp_hours')})),1,0)")
            f["Subskrypcje (narast.)"] = (f"={prev('Subskrypcje (narast.)')}+{cell('Wyśw. Shorts')}/1000*{P('sub_s')}"
                                          f"+{cell('Wyśw. long-form')}/1000*{P('sub_l')}")
            f["Godz. oglądania (narast.)"] = f"={prev('Godz. oglądania (narast.)')}+{cell('Godz. oglądania long-form')}"
            first = get_column_letter(max(2, m - 1))
            f["Wyśw. Shorts 90 dni"] = f"=SUM({first}{R['Wyśw. Shorts']}:{c}{R['Wyśw. Shorts']})"
            f["Przychód YPP Shorts (zł)"] = (f"={cell('YPP aktywny (0/1)')}*IF({cell('Wyśw. Shorts 90 dni')}>={P('s_thr')},"
                                              f"{cell('Wyśw. Shorts')}/1000*{P('rpm_s')}*{P('kurs_usd')},0)")
            f["Przychód YPP long-form (zł)"] = f"={cell('YPP aktywny (0/1)')}*{cell('Wyśw. long-form')}/1000*{P('rpm_l')}*{P('kurs_usd')}"
            f["Przychód afiliacja (zł)"] = (f"=({cell('Wyśw. long-form')}/1000*{P('cl')}+{cell('Wyśw. Shorts')}/1000*{P('cs')})"
                                            f"*{P('conv')}*{P('aov')}*{P('comm')}")
            f["Marża sklep (zł)"] = (f"=IF({cell('Nr miesiąca')}>={P('shop_start')},({cell('Wyśw. Shorts')}+{cell('Wyśw. long-form')})"
                                     f"/1000*{P('shop_ord')}*{P('shop_mrg')},0)")
            f["PRZYCHÓD RAZEM (zł)"] = (f"={cell('Przychód YPP Shorts (zł)')}+{cell('Przychód YPP long-form (zł)')}"
                                        f"+{cell('Przychód afiliacja (zł)')}+{cell('Marża sklep (zł)')}")
            f["Koszty pieniężne (zł)"] = (f"={P('c_month')}+IF({cell('Nr miesiąca')}=1,{P('c_once')},0)"
                                          f"+IF({cell('Nr miesiąca')}={P('shop_start')},{P('c_shop')},0)")
            f["WYNIK (zł)"] = f"={cell('PRZYCHÓD RAZEM (zł)')}-{cell('Koszty pieniężne (zł)')}"
            f["Wynik narastająco (zł)"] = f"={prev('Wynik narastająco (zł)')}+{cell('WYNIK (zł)')}"
            f["Pierwszy mies. wyniku narast. ≥ 0"] = (f"=IF({prev('Pierwszy mies. wyniku narast. ≥ 0')}<>0,"
                                                       f"{prev('Pierwszy mies. wyniku narast. ≥ 0')},"
                                                       f"IF({cell('Wynik narastająco (zł)')}>=0,{cell('Nr miesiąca')},0))")
            f["Godziny pracy"] = f"={cell('Shorts (szt.)')}*{P('h_s')}+{cell('Long-form (szt.)')}*{P('h_l')}+{P('h_adm')}"
            f["Przychód / godz. (zł)"] = f"={cell('PRZYCHÓD RAZEM (zł)')}/{cell('Godziny pracy')}"
            f["Wynik / godz. (zł)"] = f"={cell('WYNIK (zł)')}/{cell('Godziny pracy')}"
            for label, val in f.items():
                sh.cell(row=R[label], column=m + 1, value=val)
        sh.column_dimensions["A"].width = 34
        for m in range(2, 14):
            sh.column_dimensions[get_column_letter(m)].width = 12
            for r in range(3, len(ROWS) + 2):
                sh.cell(row=r, column=m).number_format = "#,##0.00"

    # Podsumowanie
    sm = wb.create_sheet("Podsumowanie", 0)
    sm.append(["Wskaźnik (12 mies.)"] + SCEN)
    for c in sm[1]:
        c.font = bold
    R = {label: i for i, label in enumerate(ROWS, start=2)}
    lines = [
        ("Wyświetlenia Shorts", "SUM", "Wyśw. Shorts"),
        ("Wyświetlenia long-form", "SUM", "Wyśw. long-form"),
        ("Subskrypcje na koniec", "LAST", "Subskrypcje (narast.)"),
        ("Godziny oglądania long-form (12 mies.)", "LAST", "Godz. oglądania (narast.)"),
        ("Miesięcy z aktywnym YPP", "SUM", "YPP aktywny (0/1)"),
        ("Przychód YPP Shorts (zł)", "SUM", "Przychód YPP Shorts (zł)"),
        ("Przychód YPP long-form (zł)", "SUM", "Przychód YPP long-form (zł)"),
        ("Przychód afiliacja (zł)", "SUM", "Przychód afiliacja (zł)"),
        ("Marża sklep (zł)", "SUM", "Marża sklep (zł)"),
        ("PRZYCHÓD RAZEM (zł)", "SUM", "PRZYCHÓD RAZEM (zł)"),
        ("Koszty pieniężne (zł)", "SUM", "Koszty pieniężne (zł)"),
        ("WYNIK PIENIĘŻNY (zł)", "SUM", "WYNIK (zł)"),
        ("Godziny pracy (12 mies.)", "SUM", "Godziny pracy"),
    ]
    for label, how, row in lines:
        vals = []
        for name in SCEN:
            s = f"'{name[:12]}'"
            rr = R[row]
            vals.append(f"=SUM({s}!B{rr}:M{rr})" if how == "SUM" else f"={s}!M{rr}")
        sm.append([label] + vals)
    n0 = len(lines) + 1
    extra = [
        ("Śr. godzin tygodniowo", lambda c: f"={c}{n0}/52"),
        ("Przychód / godz. (zł)", lambda c: f"={c}{n0 - 3}/{c}{n0}"),
        ("Wynik / godz. (zł)", lambda c: f"={c}{n0 - 1}/{c}{n0}"),
        ("Wynik po koszcie alternatywnym czasu (zł)",
         lambda c: "=" + c + str(n0 - 1) + "-" + c + str(n0) + "*Zalozenia!" + {"B": "C", "C": "D", "D": "E"}[c] + str(prow["h_val"])),
        ("Próg rentowności (pierwszy mies. z wynikiem narast. ≥ 0; 0 = brak w 12 mies.)", None),
        ("Przychód mies. 12 (run-rate, zł)", None),
    ]
    for label, fn in extra:
        row = [label]
        for ci, name in enumerate(SCEN):
            c = "BCD"[ci]
            s = f"'{name[:12]}'"
            if label.startswith("Próg"):
                row.append(f"={s}!M{R['Pierwszy mies. wyniku narast. ≥ 0']}")
            elif label.startswith("Przychód mies. 12"):
                row.append(f"={s}!M{R['PRZYCHÓD RAZEM (zł)']}")
            else:
                row.append(fn(c))
        sm.append(row)
    sm.column_dimensions["A"].width = 70
    for c in "BCD":
        sm.column_dimensions[c].width = 18
        for r in range(2, sm.max_row + 1):
            sm[f"{c}{r}"].number_format = "#,##0.00"
    sm.append([])
    sm.append(["Przychody przed opodatkowaniem i ZUS. Czas pracy nie jest kosztem pieniężnym – patrz wiersz z kosztem alternatywnym."])
    for r in range(1, sm.max_row + 1):
        sm[f"A{r}"].alignment = Alignment(wrap_text=True)
    wb.save(path)
    return prow


def scenario_dicts():
    return [{k: p[2][i] for k, p in zip(KEYS, PARAMS)} for i in range(3)]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "raport/model.xlsx"
    build(out)
    print("zapisano", out)
