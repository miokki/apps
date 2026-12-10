# Pipeline „kanał biblijny”: pionowe filmy rysowane kodem

Wszystko działa lokalnie: Python, Pillow, numpy, ffmpeg i espeak-ng (z pakietu PyPI w venv).
Bez sieci, bez kont, bez modeli generatywnych.

## Instalacja (jednorazowo, z katalogu repo)

```bash
python3 -m venv .venv
.venv/bin/pip install pillow numpy openpyxl espeakng-loader
# ffmpeg musi być w systemie (ffmpeg -version)
```

## Nowy film w 4 krokach

1. **Skopiuj scenariusz** z `src/scenariusze/` (np. `gwiazda_betlejemska.json`) i zmień:
   - `style`: `akta` (dokumentalny kolaż) albo `obraz` (malowana opowieść);
   - `scenes[]`: każda scena ma `kind`, `voice` (tekst lektora) i `params`.
2. **Podgląd klatek** (kilka sekund):
   ```bash
   .venv/bin/python -I src/make_video.py src/scenariusze/MOJ.json /tmp/podglad --stills
   ```
3. **Render z głosem tymczasowym (syntezator)**, ok. 2–3 min na 90 s filmu:
   ```bash
   .venv/bin/python -I src/make_video.py src/scenariusze/MOJ.json raport/proby/MOJ
   ```
4. **Render z Twoim głosem.** Nagraj każdą scenę osobno jako `scene_01.wav`, `scene_02.wav`…
   (mono, 44,1 kHz) do jednego katalogu, a potem:
   ```bash
   .venv/bin/python -I src/make_video.py src/scenariusze/MOJ.json raport/proby/MOJ --voice-dir ~/nagrania/MOJ
   ```
   Czas każdej sceny wynika wtedy z długości nagrania, a plakietka „głos tymczasowy” znika.

Wynik w katalogu wyjściowym: `film.mp4`, `napisy.srt` (do wgrania jako napisy na YouTube),
`lektor.wav`, `timing.json` (czasy scen i czas renderu).

## Rodzaje scen

| styl | `kind` | parametry |
|---|---|---|
| akta | `title` | `case_no`, `title`, `subtitle`, `stamp` |
| akta | `card` | `head`, `body`, `font` (serif/serif_italic/mono/sans), `size`, `hl` (nr linii do zakreślenia), `hl_at`, `stamp`, `tag`, `big` |
| akta | `timeline` | `head`, `range` [od, do] (lata p.n.e.), `events` [[rok, opis, wyróżnione]] |
| akta | `starchart` | `mode` (`triple`/`comet`/`merge`), `tag`, `caption`, `big`, `constellation` |
| akta | `map` | `head`, `east`, `leg2` |
| akta | `verdict` | `stamp`, `line` |
| akta | `sources` | `head`, `items[]` |
| obraz | `harbor` | `title` (`\n` = nowa linia), `subtitle` |
| obraz | `scroll` | `head`, `items[]`, `marks[]` (✓ / ?) |
| obraz | `nighthouse` | `count` (ile mieszków) |
| obraz | `bishop` | — |
| obraz | `storm` | `calm_at` (0–1, moment uspokojenia) |
| obraz | `voyage` | `big` (np. rok) |
| obraz | `winter` | `line` (cytat) |
| obraz | `psources` | `head`, `items[]` |

Każda scena może mieć `min_dur` (minimalny czas w sekundach).

## Zasady redakcyjne wbudowane w pipeline
- Bez twarzy Jezusa, Maryi i świętych: postacie występują jako symbole albo sylwetki od tyłu.
- Plansza źródeł na końcu każdego filmu.
- Cytaty biblijne z przekładu w domenie publicznej (Wujek). Biblii Tysiąclecia używaj tylko
  w granicach prawa cytatu albo po uzyskaniu zgody Pallottinum (zob. `raport/RAPORT.md` §3.3).

## Pliki
- `make_video.py`: orkiestracja (TTS → czasy → klatki → ffmpeg).
- `tts_pl.py`: espeak-ng przez ctypes (głos zastępczy).
- `vidlib.py`: wspólne narzędzia (tekstury, karty, napisy, easing).
- `akta.py`, `obraz.py`: biblioteki scen.
- `model_finansowy.py`, `weryfikuj_model.py`: model 12-miesięczny i jego samokontrola.
- `wariant_limit_czasu.py`: wariant bazowy w budżecie ok. 5 h/tydz. (A-29).
- `eksport_scenariusza.py`: JSON scenariusza → czytelny `scenariusz.md`.
- `samokontrola.py`: Etap 6 (ffprobe + pełne dekodowanie filmów, model, liczby w raporcie, linki).
