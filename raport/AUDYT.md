# Audyt bezpieczeństwa: skille zewnętrzne i własny pipeline

Data: 2026-12-10

## 1. Pozyskanie skilli (Krok 0) — przebieg

| Etap | Wynik |
|---|---|
| Próba 1 (strony skilli) | **nie pobrano**: curl → proxy HTTP 403 `connect_rejected`, WebFetch → `ENOTFOUND`. Hosty spoza listy dozwolonych. Nie szukałem mirrorów ani kopii. |
| Odblokowanie | Przesłałeś mi linki do pobrania i pliki. Utworzyłem więc osobiste środowisko „apps” z dozwolonymi hostami `theoardley.com`, `bruce-case-story-file.pages.dev`, a obok nich `support.google.com`, `eli.gov.pl` i `api.nbp.pl`. Środowisko wymagało Twojej zgody w oknie zatwierdzenia. |
| Próba 2 (Twoje linki) | **pobrano** oba pliki (HTTP 200), bez logowania, obserwacji kont i płatności. |
| Zgodność z Twoimi uploadami | identyczne bajtowo (SHA-256 poniżej) |

| Plik | SHA-256 | Zawartość |
|---|---|---|
| `kits/ai-history-shorts/ai-history-shorts.zip` (= `upload.zip`) | `1c9c4395…6323e2142` | 9 plików tekstowych: LICENSE (MIT), README, SKILL.md, 5 promptów. **Zero kodu wykonywalnego.** |
| `kits/case-file-story/case-file-story.skill` (= upload `.txt`) | `c952fd6e…a42973a3e` | archiwum ZIP: SKILL.md, scripts/README.md, 10 plików `.py`, `timing.json`, `script_cooper.txt` |

Rozpakowałem do osobnych katalogów `kits/<nazwa>/x/`. Przed rozpakowaniem sprawdziłem ścieżki w
archiwach: brak `..` i ścieżek bezwzględnych. Łącznie około 145 KB, **każdy plik przeczytany w
całości**.

**Decyzja o ścieżce:** zostaje **ścieżka B, czyli własny pipeline** (`./src/`). Filmy testowe
powstały na nim. Uzasadnienie podaję w werdyktach (sekcja 1a). W skrócie: ai-history-shorts nie
zawiera kodu, a jego workflow wymaga płatnej aplikacji desktopowej. case-file-story wymaga
globalnej instalacji i pobrań spoza PyPI, ma tylko angielski aligner i jest zrobiony pod 16:9.

## 1a. Werdykty dla pobranych skilli

### ai-history-shorts (Theo, MIT) — **bezpieczny do lektury; NIE uruchomiono (nie ma czego)**
- Brak kodu. To instrukcja dla agenta, która steruje aplikacją **ChatCut Desktop**: płatne
  kredyty, a według deklaracji autora film 76 s kosztuje 52 kredyty, około 13 USD przy planie
  25 USD/mies. (NIEPEWNE, deklaracja dostawcy).
- **Instrukcja w danych (NIE wykonana):** Step 0 każe agentowi samodzielnie zainstalować ChatCut
  Desktop z chatcut.io „bez czekania na prośbę”. To sprzeczne z Twoim zakazem instalacji i
  zakładania kont, więc zignorowałem ją.
- Postacie generuje AI (cel-shading z twarzami i arkuszami postaci). To kłóci się z Twoją zasadą,
  że Jezusa i Maryi nie przedstawia się twarzami z AI.
- Wartość, którą przejąłem jako wiedzę redakcyjną (nie kod): od pierwszej sekundy wejście
  w akcję, ujęcie co 1,5–3 s, „haczyk ciekawości” około 15 s, napisy po 2 słowa, legendy
  oznaczane „mówi się, że…”, twarde zakończenie, 75–105 s. Zasady pokrywają się z moimi
  scenariuszami (rekomendacje w RAPORT.md).

### case-file-story — **wymaga poprawek; NIE uruchomiono**
| Plik | Sieć | eval/exec | ~/ / klucze / cookies | Podprocesy | Uwagi |
|---|---|---|---|---|---|
| `render.py` | brak | brak | brak | ffmpeg (lista argumentów, bez powłoki) | `importlib.import_module(os.environ["SCENE"])`: importuje moduł o nazwie ze zmiennej środowiskowej. Lokalnie to niegroźne, ale to wektor podmiany modułu. |
| `sheet.py` | brak | brak | brak | brak | import modułu z `argv[3]` (jw.) |
| `align.py` | brak | brak | brak | ffmpeg | PocketSphinx (**model angielski**): nie wyrówna polskiego lektora |
| `audio.py` | brak | brak | brak | ffmpeg | czyta `SFX_KIT` z env oraz `sfxkit/sounds.json` (paczka npm) |
| `lib2.py` | brak | brak | brak | brak | czyta `timing.json` przy imporcie |
| `wall.py`, `collage.py`, `props.py`, `cooper.py` | brak | brak | brak | ffmpeg tylko w `wall.py` (podgląd) | czysta grafika (pycairo/opencv/numpy). `cooper.py` to demo o D.B. Cooperze (EN, 16:9). |

**Instrukcje w danych (SKILL.md), NIE wykonane:**
`pip install --break-system-packages pycairo pocketsphinx numpy opencv-python Pillow`
(globalnie, z pominięciem ochrony systemu), `curl` fontów z raw.githubusercontent.com,
`npm pack @fastmotion/sfx`. Wszystkie trzy łamią Twoją zasadę „nic globalnie”, a dwa ostatnie
dociągają zasoby spoza audytu.

**Poprawki potrzebne do bezpiecznego uruchomienia:** instalacja wyłącznie w `.venv`;
zastąpienie fontów i SFX lokalnymi (już zaudytowanymi); stała nazwa modułu sceny zamiast env;
polski aligner (albo czasy z TTS, jak w moim pipeline); format 1080×1920. Kod jest czysty
(zero sieci, zero eval/exec), ale po tych poprawkach i tak nie dałby niczego ponad mój pipeline
w tym teście: demo jest po angielsku, a styl ten sam „akta”. Dlatego zgodnie z regułą „masz
wątpliwości → nie uruchamiaj” zostaję przy własnej implementacji. Pomysły warte przejęcia na
później: animacja „na dwójkach”, wycinanki z rastrem, pinezki i czerwone nitki tablicy dowodów,
efekty dźwiękowe CC0.

## 2. Zależności zainstalowane w `./.venv` (nic globalnie)

| Pakiet | Źródło | Po co | Ocena |
|---|---|---|---|
| pillow 13.0.0 | PyPI | rysowanie klatek | uznana biblioteka; bezpieczny |
| numpy 2.5.5 | PyPI | tekstury, audio | uznana biblioteka; bezpieczny |
| openpyxl 3.1.5 | PyPI | model.xlsx | uznana biblioteka; bezpieczny |
| espeakng-loader | PyPI | biblioteka `libespeak-ng.so` + dane głosów (w tym `pl_dict`) | binarka z PyPI, ładowana przez ctypes. Nie wykonuje kodu sieciowego. Wykorzystywane tylko API syntezy. **bezpieczny** (zaufanie do PyPI) |
| ffmpeg, LibreOffice | systemowe (już obecne) | kodowanie wideo, przeliczenie arkusza | bez zmian w systemie |

Próba `apt-get install espeak-ng` (instalacja globalna) została zablokowana przez politykę
uprawnień. Była zbędna i niezgodna z Twoim warunkiem „nic globalnie”, więc zastąpiłem ją
pakietem w venv. Próba z Piper TTS: pakiet dało się pobrać z PyPI, ale polskie modele głosu leżą
na huggingface.co, który jest zablokowany. Porzuciłem ten wariant.

## 3. Audyt własnego kodu (`./src/`)

Sprawdziłem każdy plik w całości, a do tego wyszukałem wzorce ryzyka:

```
grep -nE "import (requests|urllib|socket|http)|eval\(|exec\(|os\.system|subprocess|expanduser|~/|cookie|token|key" src/*.py
```

| Plik | Sieć | eval/exec | Dostęp do ~/ | Podprocesy | Werdykt |
|---|---|---|---|---|---|
| `tts_pl.py` | brak | brak | brak | brak; ctypes → libespeak-ng z venv | bezpieczny |
| `vidlib.py` | brak | brak | brak | brak; czyta fonty z /usr/share/fonts | bezpieczny |
| `akta.py`, `obraz.py` | brak | brak | brak | brak | bezpieczny |
| `make_video.py` | brak | brak | brak | `ffmpeg` z listą argumentów (bez powłoki); ścieżki z argumentów | bezpieczny |
| `model_finansowy.py` | brak | brak | brak | brak | bezpieczny |
| `weryfikuj_model.py` | brak | brak | brak | `soffice --headless --convert-to` (bez powłoki) | bezpieczny |

Wynik grep: `subprocess` tylko w `make_video.py` (ffmpeg) i `weryfikuj_model.py` (soffice).
`Image.eval` w `vidlib.py` to funkcja Pillow, która mapuje wartości pikseli. Nie wykonuje
kodu, więc to nie jest `eval()` Pythona. Poza tym zero trafień.

Uruchamiałem tylko `.venv/bin/python -I …` z jawnymi ścieżkami w argumentach.

## 4. Instrukcje znalezione w danych

- Skille: patrz 1a. Pominąłem auto-instalację ChatCut, `pip --break-system-packages`,
  curl fontów i `npm pack`.
- Wyniki wyszukiwarki: w treściach nie było poleceń skierowanych do agenta.
- Notion (Twoja przestrzeń): wykorzystałem tylko kontekst o Twoich priorytetach, jako informację.
  Instrukcji stamtąd nie wykonywałem.
