"""Eksport scenariusza JSON do czytelnego Markdown (tekst lektora + źródła).
Użycie: python -I src/eksport_scenariusza.py scenariusz.json wyjscie.md"""
import json, sys

def main(src, dst):
    d = json.load(open(src, encoding="utf-8"))
    out = [f"# Scenariusz: {d['title']}", "",
           f"Styl: `{d['style']}`. Głos w próbie: syntezator (ZASTĘPSTWO). Docelowo nagrywa autor.", "",
           "| # | Scena (typ) | Tekst lektora | Na ekranie |", "|---|---|---|---|"]
    words = 0
    sources = []
    for i, s in enumerate(d["scenes"], 1):
        p = s.get("params", {})
        screen = []
        for k in ("title", "subtitle", "text", "quote", "ref", "head", "stamp", "verdict", "label"):
            if isinstance(p.get(k), str):
                screen.append(p[k].replace("\n", " "))
        if "items" in p and s["kind"] in ("sources", "psources"):
            sources = p["items"]
        words += len(s["voice"].split())
        out.append(f"| {i} | {s['kind']} | {s['voice']} | {' · '.join(screen)} |")
    out += ["", f"Liczba słów lektora: {words} (przy ~150 sł./min ≈ {words/150*60:.0f} s).", "",
            "## Źródła pokazane w filmie", ""] + [f"- {x}" for x in sources]
    out += ["", "Status weryfikacji poszczególnych twierdzeń: `raport/zrodla.md`, sekcja F."]
    open(dst, "w", encoding="utf-8").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
