# Kanał biblijny: audyt, test i wycena

Data: 10.12.2026. Wykonanie autonomiczne. Pliki: `raport/` i `src/`.
Oznaczenia: **[Z-xx]** to źródło z `zrodla.md`, **[A-xx]** to założenie z `ZALOZENIA.md`.
Statusy źródeł: ZWERYFIKOWANE / NIEPEWNE / BRAK ŹRÓDŁA.

---

## STRONA 1: PODSUMOWANIE

**Rekomendacja: GO z warunkami, jako apostolat z limitem czasu, a nie źródło dochodu w 2027 r.**

1. **Pieniądze w 12 miesięcy są bliskie zera.** Od 1.02.2027 przychód z reklam w Shorts dostaje
   tylko kanał z ≥10 mln wyświetleń Shorts w 90 dni [Z-02, ZWERYFIKOWANE]. Mały polski kanał
   katolicki tego progu nie przekroczy. Jedyną drogą do YPP jest long-form: 1000 subskrypcji i
   4000 h [Z-03]. Model (formuły w `model.xlsx`, arytmetyka sprawdzona kodem, 0 rozbieżności)
   daje w 12 mies. przychód:
   **pesymistycznie 7 zł, bazowo 287 zł, optymistycznie 7 072 zł**. Wynik po kosztach:
   −1 353 / −1 073 / +4 312 zł. W bazowym i pesymistycznym YPP nie zostaje osiągnięty.
2. **Głównym kosztem jest czas.** Pełny plan to 3 Shorts tygodniowo i 1 long-form miesięcznie,
   czyli ok. **13,7 h tygodniowo** [model, bazowy]. Przy etacie i kancelarii realne jest
   4–6 h [A-29]. Wariant mieszczący się w tym limicie daje 4,85 h/tydz. i ok. 95 zł przychodu
   w 12 mies.
3. **Najlepszy format to „Akta”** (19/25 pkt). Animacja malowana ma 16/25, „Ewangelia dnia”
   17/25 (tabela w rozdz. 5.1). „Akta” najlepiej znoszą przejście do long-form, a tylko
   long-form daje YPP. „Ewangelia dnia” ma problem licencyjny (Lekcjonarz/BT) i najsilniejszą
   konkurencję.
4. **Test techniczny się udał.** Własny pipeline (Python + ffmpeg, koszt 0 zł) zrobił 2 filmy
   1080×1920 z polskim lektorem-syntezatorem (wyraźnie oznaczonym jako ZASTĘPSTWO) i napisami,
   bez twarzy Jezusa i Maryi. Renderowanie trwa ok. 7,7× dłużej niż film (np. 103,1 s
   filmu = 792 s pracy maszyny). Wąskim gardłem jest Twój czas na research i nagranie,
   a nie produkcja.
5. **Pobrane skille:** zaudytowane, żadnego nie uruchomiłem. ai-history-shorts nie ma kodu, za to
   każe agentowi samemu zainstalować płatną aplikację ChatCut. case-file-story wymaga poprawek:
   globalny `pip --break-system-packages`, pobrania spoza audytu, aligner tylko po angielsku
   [AUDYT.md].
6. **Prawo:** Biblię Tysiąclecia chroni prawo autorskie, a prawa ma Pallottinum [Z-11]. Cytat w
   granicach art. 29 pr. aut. jest dozwolony, ale codzienne czytanie pełnych perykop to już nie
   cytat. Wujek z 1599 r. jest w domenie publicznej [Z-12]. Uwspółcześnione wydania tylko
   NIEPEWNE.
7. **Warunki GO:** (a) to ma być jedyny projekt poboczny, a priorytetem 2027 pozostaje zmiana
   pracy; (b) limit 5 h/tydz.; (c) kryteria wyjścia po 90 dniach (rozdz. 6.2); (d) „Akta” jako
   format wiodący z wersją long-form; (e) bez sklepu przed 1000 subskrypcji; (f) konsultacja
   teologiczna przy tematach o cudach; (g) własny głos najpóźniej od 4. tygodnia.

| | Pesym. | Bazowy | Optym. | Bazowy z limitem 5 h |
|---|---:|---:|---:|---:|
| Wyświetlenia Shorts / 12 mies. | 71 627 | 470 596 | 2 691 474 | 144 799 |
| Subskrypcje (koniec) | 86 | 914 | 7 503 | 321 |
| YPP (mies. aktywnych) | 0 | 0 | 6 | 0 |
| Przychód (zł) | 7,28 | 286,97 | 7 071,55 | 94,96 |
| Wynik po kosztach (zł) | −1 352,72 | −1 073,03 | 4 311,55 | −1 265,04 |
| Godziny / tydzień | 10,4 | 13,7 | 17,4 | 4,85 |
| Przychód / godzinę (zł) | 0,01 | 0,40 | 7,82 | 0,38 |

Wszystkie wskaźniki zasięgu (wyświetlenia, wzrost, konwersje) to **ZAŁOŻENIA** [A-24]. Nie ma
publicznych danych dla polskiej niszy katolickiej.

---

## 1. Krok 0 i audyt kodu (szczegóły: `AUDYT.md`)

- **Próba 1:** strony skilli były zablokowane przez sieć sesji (proxy 403 / DNS). Nie obchodziłem
  blokady przez mirrory.
- **Próba 2:** przysłałeś linki i pliki. Za Twoją zgodą (okno zatwierdzenia) utworzyłem
  środowisko z tymi hostami. Oba pliki pobrałem bez logowania, obserwacji konta i płatności.
  Są identyczne bajtowo z Twoimi uploadami (SHA-256).
- **Werdykty:** *ai-history-shorts*: bezpieczny do lektury, brak kodu, nie uruchomiono.
  *case-file-story*: wymaga poprawek, nie uruchomiono. Kod jest czysty (zero sieci, zero
  eval/exec, brak dostępu do `~/`), ale instrukcja instalacji łamie Twoje zasady, a efekt nie
  wniósłby nic ponad własny pipeline.
- **Instrukcje w danych, których nie wykonałem:** auto-instalacja ChatCut Desktop,
  `pip install --break-system-packages`, `curl` fontów z GitHuba, `npm pack @fastmotion/sfx`.
- **Wybrana ścieżka: B, własny pipeline** (`src/`, opis w `src/README.md`). Wszystko w `.venv`,
  uruchamiane przez `python -I` ze ścieżkami w argumentach. Audyt własnego kodu: wszystkie pliki
  ocenione jako bezpieczne.
- **Wiedzę redakcyjną** z ai-history-shorts przejąłem jako dane, nie kod: wejście w akcję od
  pierwszej sekundy, ujęcie co 1,5–3 s, „haczyk” ok. 15 s, napisy krótkie, legendy oznaczane
  „mówi się, że…”, twarde zakończenie.

## 2. Test: dwa filmy (`raport/proby/`)

### 2.1 Co powstało
| Film | Styl | Długość | Plik | Scenariusz ze źródłami |
|---|---|---|---|---|
| „Gwiazda betlejemska – akta sprawy” | kolaż / akta (karty, oś czasu, mapa nieba, trasa, werdykt) | 103,1 s | `proby/gwiazda_betlejemska/film.mp4` | `scenariusz.md` |
| „Św. Mikołaj z Miry” | malowana opowieść (port, zwój, dom nocą, biskup od tyłu, burza, rejs do Bari) | 80,6 s | `proby/sw_mikolaj/film.mp4` | `scenariusz.md` |

Parametry: 1080×1920, 30 kl./s, H.264 + AAC, napisy wypalone i osobny `napisy.srt`.

**Zasady treści.** Brak twarzy Jezusa, Maryi i świętych. Są symbole (gwiazda, żłób, mieszki,
pastorał), a Mikołaj to sylwetka od tyłu. Każda klatka ma plakietkę „GŁOS TYMCZASOWY:
SYNTEZATOR”. Legendy są nazwane „tradycją”. W „Gwieździe” werdykt brzmi „sprawa otwarta”, bez
przesądzania hipotez.

**Poprawka po samokontroli.** Usunąłem z „Gwiazdy” zdanie „Saturna łączono z Żydami”, bo w tej
sesji go nie zweryfikowałem. Datę dzieła Keplera złagodziłem (S-02 NIEPEWNE). Film
wyrenderowałem ponownie. Przy kontroli klatek wyszedł też błąd animacji: w „Dowodzie A”
licznik kończył na „zbliżenia: 1/3”, bo tor Jowisza przecinał Saturna tylko raz. Poprawiłem
tor (pętla wsteczna, trzy zbliżenia, licznik 3/3) i film wyrenderowałem jeszcze raz. Podane
czasy dotyczą ostatniego renderu.

### 2.2 Zmierzony czas i koszt (maszyna: 4 vCPU, bez GPU)
| Film | Długość filmu | Czas renderu + kodowania | Krotność czasu rzeczywistego |
|---|---:|---:|---:|
| Gwiazda | 103,1 s | 792 s | 7,7× |
| Mikołaj | 80,6 s | 590 s | 7,3× |

- **Koszt pieniężny produkcji: 0 zł.** Wszystko jest open source i lokalne, nie ma subskrypcji.
  Dla porównania autor ai-history-shorts deklaruje ok. 13 USD (ok. 53 zł po kursie NBP 4,0965
  [Z-10]) za film 76 s w ChatCut [Z-18, NIEPEWNE, deklaracja dostawcy].
- **Jednorazowy koszt budowy pipeline'u:** wykonałem go ja w tej sesji. Gdybyś robił to sam,
  liczyłbym 20–40 h programisty (szacunek, BRAK ŹRÓDŁA). Teraz jest gotowy.
- **Czas człowieka na kolejny film** (szacunek [A-15], założenia `h_s`/`h_l` w modelu):
  research i scenariusz ze źródłami 1,5–2,5 h, nagranie głosu 0,5 h, ustawienie scen w JSON
  i kontrola 0,5–1 h. Razem **3–4 h na Short**. Long-form 10–14 h.
- **Ograniczenia pipeline'u:** grafika jest proceduralna (prosta, „rysowana kodem”), a syntezator
  brzmi sztucznie. Pipeline nadaje się do prototypu i do formatu „Akta”. Animacja malowana na
  poziomie konkurencyjnym wymagałaby ręcznych ilustracji albo generatora obrazów, czyli
  dodatkowego kosztu i ryzyka „masowości” [Z-01].

## 3. Weryfikacja faktów (pełne tabele: `zrodla.md`)

| Obszar | Ustalenie | Status |
|---|---|---|
| RPM Shorts vs long-form PL | Średni RPM AdSense dla PL ok. 1,73 USD/1000 (cały YT). Shorts 0,03–0,07 USD/1000. Shorts dają 3–14% RPM long-form. Brak danych dla niszy religijnej. | NIEPEWNE [Z-05, Z-06] |
| Shorts po 1.02.2027 | Przychód tylko przy ≥10 mln kwalifikowanych wyświetleń w 90 dni | ZWERYFIKOWANE [Z-02] |
| Próg YPP | 1000 subskrypcji + 4000 h (long-form) lub 10 mln Shorts / 90 dni | ZWERYFIKOWANE [Z-03] |
| Próg dla nowych od 2027 | 8000 h / 20 mln | NIEPEWNE [Z-04]. Wrażliwość: opt. YPP w 10. zamiast 7. mies., −640 zł |
| AI / „treści nieautentyczne” | Od 15.07.2025 nowa nazwa zasady. Nie zarabiają treści masowe, szablonowe i AI „bez oryginalnych spostrzeżeń twórcy”. Animacje i nierealistyczne treści są zwolnione z etykiety syntetycznej. | ZWERYFIKOWANE [Z-01 – strona PL pobrana, Z-14] |
| Biblia Tysiąclecia | Prawa przy Pallottinum. Użycie poza cytatem wymaga zgody. | ZWERYFIKOWANE [Z-11] |
| Wujek | Przekład 1599 w domenie publicznej. Wydania uwspółcześnione: status niepewny. | ZWERYFIKOWANE / NIEPEWNE [Z-12, Z-12b] |
| Lekcjonarz | osobny status licencyjny | BRAK ŹRÓDŁA [Z-11c] |
| Afiliacja | Izajasz 8% netto, polecony klient pamiętany 12 mies. Familis 10%. Tolle 7%. Gloria24 2–8%. Empik do 12% (Awin). | ZWERYFIKOWANE (Izajasz) / NIEPEWNE (reszta) [Z-08…Z-08d] |
| Sklep POD | Marża ok. 20–30 zł na koszulce | NIEPEWNE [Z-09] |
| Konkurencja | Langusta na palmie ok. 1 mln subskrypcji. Samołyk ok. 120 tys. Sowinsky ok. 116 tys. Ksiądz z osiedla ok. 80 tys. Badanie MDPI: 8 strategii katolickich TikTokerów. | NIEPEWNE [Z-15…Z-17] |
| TikTok PL: zasięgi katolickich kont | — | BRAK ŹRÓDŁA [Z-17b] |

Ograniczenie sieci: na początku sesji działała tylko wyszukiwarka. Po zmianie środowiska
pobrałem bezpośrednio ELI (prawo autorskie), API NBP i stronę zasad YPP. Pozostałe strony
sklepów i blogów znam z wyników wyszukiwarki, więc przed decyzją finansową otwórz je sam.

## 4. Analiza

### 4.1 Formaty: mocne i słabe strony
| Format | Mocne | Słabe |
|---|---|---|
| **1. Akta** (śledztwa: Całun, cuda eucharystyczne, Piłat, gwiazda) | Mocny „haczyk”, zgodny z modą na true crime i Vox. Naturalnie rozwija się do 8–15 min long-form, czyli drogi do YPP. Jako prawnik masz wiarygodność w „ocenie dowodów”. Mało polskiej konkurencji w tym formacie (obserwacja, BRAK ŹRÓDŁA ilościowego). | Research jest drogi. Duże ryzyko sensacjonalizmu i błędów (Całun, cuda to tematy sporne). Pula tematów ograniczona, ok. 50–100 dobrych. |
| **2. Animacja malowana** (Biblia, święci) | Ponadczasowa, kalendarz świętych daje tematy na lata, rodzinna widownia. | Najdroższa (ilustracje). Ryzyko oznaczenia „made for kids”, które oznacza niższe RPM i wyłączone komentarze (BRAK ŹRÓDŁA liczbowego). Pokusa użycia generatora AI prowadzi w stronę „treści nieautentycznych” [Z-01]. Ryzyko ikonograficzne. |
| **3. Ewangelia dnia + refleksja** | Najtańsza, codzienny rytm, budowanie nawyku widza. | Ogromna konkurencja (księża, zakony, Langusta) [Z-15]. Tekst czytań to Lekcjonarz/BT, wymaga licencji [Z-11, Z-11c]. Codzienny szablon ociera się o „powtarzalność” [Z-01]. Refleksja świeckiego bez misji kanonicznej niesie ryzyko teologiczne i reputacyjne. |

### 4.2 Ryzyka
| Rodzaj | Ryzyko | Ocena | Środek zaradczy |
|---|---|---|---|
| Prawne | Przekroczenie prawa cytatu przy BT/Lekcjonarzu | średnie | Wujek 1599 albo własna parafraza z sigłum. Cytaty BT krótkie i z komentarzem. Przy pełnych perykopach pisemne zapytanie do Pallottinum. |
| Prawne | Muzyka i grafika osób trzecich | niskie | Własna synteza muzyki (już w pipeline), własne grafiki, biblioteka YT Audio. |
| Prawne / zawodowe | Wizerunek radcy prawnego i reklama usług prawnych na kanale | średnie | Nie łączyć kanału z kancelarią. Bez „porad prawnych”. Sprawdzić Kodeks Etyki Radcy Prawnego przed ujawnieniem tożsamości (⚠️ nie weryfikowałem w tej sesji). |
| Prawne / konsumenckie | Fałszywe opinie przy sklepie | wysokie, jeśli kusi | Zero kupionych lub fikcyjnych opinii. To nie tylko naruszenie zasad platform, ale też ryzyko praktyk nieuczciwych (⚠️ przepis niezweryfikowany w tej sesji). |
| Platforma | Shorts bez przychodu do 10 mln / 90 dni | pewne | Strategia long-form [Z-02]. |
| Platforma | „Treści nieautentyczne” przy masowej, szablonowej produkcji | średnie | Własny głos, własna teza, źródła na ekranie, różnorodne formy [Z-01]. |
| Platforma | Oznaczenie syntetyczne dla realistycznego głosu AI | niskie | Syntezator tylko w prototypie. Docelowo Twój głos [Z-14]. |
| Reputacyjne | Błąd faktograficzny w „Aktach” wypunktowany przez sceptyków | średnie | Kontrola źródeł (`zrodla.md`, sekcja F), „sprawa otwarta” zamiast werdyktów, errata w opisie. |
| Teologiczne | Upraszczanie dogmatów, mylenie legendy z faktem, temat cudów | średnie | Konsultacja z kapłanem lub teologiem przy tematach spornych. Etykieta „tradycja”. Brak twarzy Jezusa i Maryi. |
| Osobiste | Rozproszenie: projekt nr 20 w lejku pomysłów, konkurencja ze zmianą pracy | **wysokie** | Kanał jako jedyny projekt poboczny, limit 5 h, kryteria wyjścia [A-05, A-29]. |

### 4.3 Realny czas
- Pełny plan bazowy: **13,7 h tygodniowo** (714 h w roku). To dodatkowy etat na 1/3.
- Twój budżet [A-29]: 4–6 h. Wynika z tego maksymalnie **1 Short tygodniowo i 1 long-form co
  6–8 tygodni**.
- W okresie Adwentu i Bożego Narodzenia warto **jednorazowo** zrobić 2 Shorts tygodniowo,
  produkując je z wyprzedzeniem.

## 5. Wycena

### 5.1 Punktacja formatów (1–5, wyżej = lepiej; „koszt” 5 = tani)
| Kryterium | Akta | Animacja malowana | Ewangelia dnia |
|---|:-:|:-:|:-:|
| Atrakcyjność | 5: haczyk śledczy, ciekawość, przewaga nad „gadającą głową” | 4: emocje i opowieść, ale wizualnie konkuruje z dużymi studiami | 2: rynek nasycony [Z-15] |
| Wiarygodność | 4: źródła na ekranie, warsztat prawnika. Minus za sporne tematy. | 3: legendy i ikonografia, łatwo o uproszczenia | 4: tekst Pisma, ale refleksja świeckiego |
| Koszt (czas/pieniądz) | 3: research 2–3 h na Short | 2: ilustracje albo AI, najdroższa | 5: najtańsza. Minus licencja [Z-11c]. |
| Skalowalność | 3: ok. 50–100 tematów, potem trzeba nowych serii | 4: kalendarz świętych i cała Biblia | 5: codziennie |
| Potencjał przychodu | 4: naturalny long-form, czyli YPP [Z-02, Z-03] | 3: ryzyko „made for kids” | 2: krótkie formy, Shorts bez przychodu [Z-02] |
| **Suma** | **19** | **16** | **18** |

„Ewangelia dnia” ma dużo punktów za koszt i skalowalność, ale przegrywa w dwóch kryteriach,
które decydują o sensie projektu: atrakcyjności i przychodzie. Dlatego zostaje formatem
uzupełniającym, np. w niedziele i na uroczystości.

### 5.2 Model 12-miesięczny (`model.xlsx`)
- Arkusze: `Zalozenia` (żółte komórki wejściowe ze źródłem), `Pesymistyczn` / `Bazowy` /
  `Optymistyczn` (12 miesięcy, XII 2026 – XI 2027, wszystko formułami) oraz `Podsumowanie`.
- Kluczowe założenia i ich źródła:

| Parametr | Pes. / Baz. / Opt. | Źródło |
|---|---|---|
| Shorts tygodniowo | 2 / 3 / 4 | założenie |
| Long-form miesięcznie (od miesiąca) | 0,5 (4) / 1 (3) / 2 (2) | założenie |
| Wyświetlenia Shorts w 1. mies. i wzrost m/m | 500 i 5% / 1500 i 12% / 4000 i 20% | ZAŁOŻENIE [A-24] |
| Próg YPP | 1000 subskrypcji, 4000 h | [Z-03] (wrażliwość 8000 h [Z-04]) |
| Przychód Shorts | 0, dopóki nie ma 10 mln / 90 dni (formuła) | [Z-02] |
| RPM long-form | 1,0 / 1,73 / 2,5 USD | [Z-05] (baz.), reszta to założenie [A-23] |
| Kurs USD | 4,09 | [Z-10] NBP 4,0965 |
| Prowizja afiliacyjna | 8% / 8% / 10% | [Z-08], [Z-08b] |
| Marża sklepu POD | 20 / 25 / 30 zł | [Z-09] NIEPEWNE |
| Koszty | mikrofon, oświetlenie: 700–1200 zł jednorazowo, 30–80 zł mies., sklep 300–600 zł | założenie (ceny orientacyjne, BRAK ŹRÓDŁA) |
| Godziny | Short 4 / 3,5 / 3 h, long 14 / 12 / 10 h, admin 4 / 4 / 6 h mies. | [A-15] |
| Koszt alternatywny godziny | 150 zł | [A-27], tylko do porównania |

- **Wyniki:** tabela na stronie 1. Próg rentowności pieniężnej osiąga tylko wariant
  optymistyczny, w 9. miesiącu. **Po uwzględnieniu kosztu alternatywnego czasu wszystkie
  warianty są głęboko ujemne** (od −83 tys. do −131 tys. zł). Dlatego projekt broni się jako
  apostolat i inwestycja w kompetencje (głos, format, widownia), a nie jako biznes w 2027 r.
- **Samokontrola modelu:** `src/weryfikuj_model.py` przelicza arkusz w LibreOffice i porównuje
  każdą komórkę z niezależną symulacją w Pythonie. Wynik: **0 rozbieżności**.

## 6. Rekomendacja, plan, kalendarz

### 6.1 Werdykt: **GO z warunkami**
Warunki są obowiązkowe. Jeśli któregoś nie da się spełnić, werdykt zmienia się na **NO-GO do
czasu zmiany pracy**.
1. Kanał to jedyny aktywny projekt poboczny w 2027 r. Priorytetem pozostaje zmiana pracy
   [A-05].
2. Limit 5 h tygodniowo, mierzony (np. timer). Przekroczenie przez 3 tygodnie z rzędu oznacza
   ograniczenie produkcji.
3. Format wiodący: „Akta” (Shorts plus long-form „pełne akta” co 6–8 tygodni). Animacja
   malowana tylko w prostej formie (pipeline) na wybrane święta. „Ewangelia dnia” nie, dopóki
   nie ma licencji.
4. Tekst biblijny: Wujek 1599 (domena publiczna) albo krótkie cytaty BT z komentarzem i
   sigłum. Przed formatem „czytania dnia” pisemne zapytanie do Pallottinum.
5. Własny głos najpóźniej od 4. tygodnia. Syntezator tylko w prototypach.
6. Sklep dopiero przy ≥1000 subskrypcji. Afiliacja (Izajasz) od razu, z oznaczeniem linków.
7. Konsultacja teologiczna przy tematach o cudach, Całunie i objawieniach.
8. Kanał oddzielony od marki kancelarii.

### 6.2 Kryteria wyjścia (dzień 90 = 9.03.2027)
- Średnio < 300 wyświetleń na Short z ostatnich 4 tygodni: zmień format albo zakończ.
- < 100 subskrypcji: zawieś projekt do czasu zmiany pracy.
- Średnio > 6 h tygodniowo przez 4 tygodnie: ogranicz produkcję albo zakończ.
- Te progi to założenia kontrolne, nie dane rynkowe.

### 6.3 Plan na 30 dni (11.12.2026 – 9.01.2027)
| Tydzień | Zadania (ok. 5 h/tydz.) |
|---|---|
| 1 (11–17.12) | Zakładasz kanał (sam, nie agent). Nazwa i opis, banner. Mikrofon (z budżetu jednorazowego). Nagrywasz próbnie głos do „Gwiazdy” (`--voice-dir`). Rejestracja w programie Izajasz [Z-08]. Publikacja #1 i #2. |
| 2 (18–24.12) | Publikacja #3–#6 (przygotowane z wyprzedzeniem). Szablon opisu ze źródłami i oznaczeniem afiliacji. |
| 3 (25–31.12) | Publikacja #7–#10. Pierwszy przegląd statystyk (retencja w 3. i 15. sekundzie). |
| 4 (1–9.01) | #11–#14, w tym „Gwiazda betlejemska” na 6.01 z Twoim głosem. Scenariusz pierwszego long-form „Akta: Gwiazda betlejemska – pełne śledztwo” (8–12 min). Podsumowanie 30 dni i decyzja o tempie. |

### 6.4 Kalendarz pierwszych 20 tematów (seria „Adwent → Objawienie”, potem okres zwykły)
Fakty w tematach to hipotezy do researchu. Każdy przechodzi weryfikację źródeł według sekcji F
`zrodla.md`.

| # | Data | Format | Temat |
|---|---|---|---|
| 1 | nd 13.12 (III Adwentu) | Obraz | Św. Łucja: światło w najdłuższe noce (legenda oznaczona) |
| 2 | śr 16.12 | Akta | Spis ludności za Kwiryniusza (Łk 2,2): zagadka datowania |
| 3 | pt 18.12 | Obraz | Roraty: skąd Msza przy świecach |
| 4 | nd 20.12 (IV Adwentu) | Akta | Grota w Betlejem: co mówią najstarsze świadectwa |
| 5 | wt 22.12 | Obraz | Pierwsza szopka: Greccio i św. Franciszek |
| 6 | cz 24.12 (Wigilia) | Obraz | Pasterze: kim byli ludzie, którym ogłoszono jako pierwszym |
| 7 | pt 25.12 | Akta | Dlaczego 25 grudnia? Dwie hipotezy |
| 8 | so 26.12 | Obraz | Św. Szczepan: pierwszy męczennik (Dz 6–7) |
| 9 | pn 28.12 | Akta | Rzeź niewiniątek: czy jest ślad poza Ewangelią? |
| 10 | śr 30.12 | Obraz | Ucieczka do Egiptu: tradycja koptyjska (oznaczona) |
| 11 | pt 1.01 | Akta (krótko) | „Boża Rodzicielka”: skąd ten tytuł (sobór w Efezie), same symbole |
| 12 | nd 3.01 | Akta | Mędrcy: ilu ich było i skąd „trzej królowie” |
| 13 | śr 6.01 (Objawienie) | Akta | **Gwiazda betlejemska: akta sprawy** (gotowy film testowy, Twój głos) |
| 14 | śr 6.01 | Obraz | Kreda na drzwiach: co znaczy napis K+M+B / C+M+B |
| 15 | nd 10.01 (Chrzest Pański) | Obraz | Chrzest w Jordanie: gdzie to było |
| 16 | śr 13.01 | Akta | Wesele w Kanie: ile to było wina (J 2,6) |
| 17 | nd 17.01 | Obraz | Św. Antoni Pustelnik: ojciec mnichów |
| 18 | cz 21.01 | Obraz | Św. Agnieszka: męczennica z Rzymu |
| 19 | pn 25.01 | Akta | Nawrócenie Szawła: co wydarzyło się pod Damaszkiem |
| 20 | wt 2.02 | Akta | Ofiarowanie Pańskie: Symeon, Anna i Matka Boża Gromniczna |

Film o św. Mikołaju (6.12) przypada już po dacie. Zostaje jako wzorzec stylu i materiał na
6.12.2027. Popielec 2027 wypada 10.02 (Wielkanoc 28.03.2027, policzone algorytmem), więc
następna seria to „Akta Męki” na Wielki Post.

## 7. Część prawna: cytowanie Biblii, grafika, muzyka

**Wniosek:** cytować Biblię Tysiąclecia wolno w granicach prawa cytatu, ale publikacja
codziennych pełnych czytań wymaga zgody Pallottinum. Wujek z 1599 r. jest wolny.

- **Prawo cytatu.** Art. 29 pr. aut. pozwala przytaczać urywki rozpowszechnionych utworów (albo
  drobne utwory w całości) w utworze stanowiącym samoistną całość, w zakresie uzasadnionym celami
  cytatu: wyjaśnianiem, polemiką, analizą krytyczną lub naukową, nauczaniem albo prawami gatunku.
  ✅ [VER: eli.gov.pl, t.j. Dz.U. 2025 poz. 24, PDF, 10.12.2026]. Do tego art. 34: obowiązek
  podania twórcy i źródła, czyli sigłum i przekład w napisie lub opisie ✅ [VER: jw.]. Art. 35:
  użytek nie może naruszać normalnego korzystania z utworu ✅ [VER: jw.]. Film „Akta” z jednym
  wersetem i analizą mieści się w tym schemacie. Kanał, który codziennie odczytuje pełne
  perykopy BT z krótką refleksją, raczej już nie, bo tekst przestaje być ilustracją własnej
  wypowiedzi i zastępuje lekturę źródła. **Granica jest ocenna.** Rozstrzygają wykładnia i
  orzecznictwo, których w tej sesji nie badałem.
- **Przekład jako utwór zależny.** Art. 2 ust. 1–2: tłumaczenie jest przedmiotem prawa
  autorskiego ✅ [VER: jw.]. BT chroni prawo do przekładu, a nie tekst natchniony. Prawa
  wykonuje Pallottinum [Z-11].
- **Czas ochrony.** Art. 36 pkt 1: 70 lat od śmierci twórcy ✅ [VER: jw.]. Ks. Wujek zmarł
  w 1597 r., więc przekład jest wolny [Z-12]. Wydania uwspółcześnione (np. 1936, 1962) mogą mieć
  chronione opracowanie redakcyjne [Z-12b, NIEPEWNE]. Bezpiecznie jest uwspółcześniać pisownię
  samodzielnie albo korzystać ze skanów wydań z domeny publicznej.
- **Zmiany po t.j. 2025:** Dz.U. 2026 poz. 1296 (art. 22¹) i 1477 (art. 35¹) nie dotyczą
  art. 2, 29, 34, 35 ani 36 ✅ [VER: eli.gov.pl, PDF aktów zmieniających, 10.12.2026].
- **Grafika i muzyka.** Wszystko w pipeline jest generowane kodem, więc nie ma praw osób trzecich.
  Fonty pochodzą z systemu (DejaVu, Liberation) na wolnych licencjach. Własna synteza muzyki.
  Prawa autorskie do grafik i scenariuszy masz Ty jako twórca. Przy zewnętrznych ilustracjach
  potrzebna jest licencja na piśmie.
- **Licencja Lekcjonarza:** BRAK ŹRÓDŁA [Z-11c]. Rozstrzygnięcie warunkowe: jeżeli Pallottinum
  lub KEP udzieli zgody (zapewne odpłatnej lub na warunkach), „Ewangelia dnia” na tekście BT jest
  możliwa. Jeżeli nie, ten format można robić tylko na Wujku albo własnej parafrazie.

```
TRYB: PRAWNIK
PRIMARY: prawo-polskie-v2 → dr-11 (IP) — ROUTER-WCZYTANY: TAK (Skill, wcześniej w sesji; tekst przepisów odczytany z ELI w tej turze)
SECONDARY: N-D
ODRZUCONE: pisma-proste-v2 / pisma-procesowe-v3 — fragment raportu biznesowego, nie pismo (.docx nie powstaje, HYBRID-VAL nie dotyczy)
PROFIL: LEKKI — rdzeń R-1…R-5: TAK
ODROCZONE: orzecznictwo do granic prawa cytatu — nie badane (oznaczone jako ocenne)
WERSJA ROUTERA: 3.81
RESOLVER: shared → plugins/synced/…/shared; DUPLIKATY: BRAK
WYJ-GATE: S1 art. 29¹, 29² (parodia, włączenie niezamierzone) — nie dotyczą; S2 art. 23–35 dozwolony użytek — art. 34, 35 uwzględnione; S3 akt powiązany — brak (licencja = umowa); S4 nowelizacje 2026 — nie dotyczą art. 29.
REM-GATE: oś „Ewangelia dnia na BT” = rozstrzygnięcie warunkowe (licencja tak / nie → Wujek / parafraza).
```

---
⚖️ **Zastrzeżenie:** Niniejsza analiza ma charakter informacyjny. Nie stanowi
porady prawnej ani opinii prawnej w rozumieniu art. 4 ust. 1 ustawy z dnia 26 maja 1982 r.
– Prawo o adwokaturze ani art. 6 ust. 1 ustawy z dnia 6 lipca 1982 r. o radcach prawnych.
Weryfikacja przepisów: ELI (RZĄD 1).
Orzecznictwo: orzeczenia.ms.gov.pl / sn.pl. Każda analiza wymaga weryfikacji
pod kątem aktualnego stanu prawnego i okoliczności konkretnej sprawy.

## 8. Samokontrola (Etap 6)
| Kontrola | Wynik | Status |
|---|---|---|
| Film `gwiazda_betlejemska` | h264 1080×1920 30/1, audio aac, 103.11 s, pełne dekodowanie bez błędów: TAK | OK |
| Film `sw_mikolaj` | h264 1080×1920 30/1, audio aac, 80.64 s, pełne dekodowanie bez błędów: TAK | OK |
| Model `model.xlsx` | formuły przeliczone w LibreOffice i porównane z niezależną symulacją: rozbieżności 0 | OK |
| Liczby z tabeli podsumowania (przychód, wynik × 3 scenariusze) | zgodne z symulacją: wszystkie | OK |
| Linki w `zrodla.md` (51) | 200 OK: 9; zablokowane przez politykę sieci sesji (nie da się sprawdzić, nie oznacza martwego linku): 41; inne: 403 https://theoardley.com/dl/ai-history-shorts.zip | częściowo |

Inne kontrole ręczne: każda liczba w raporcie ma kod źródła [Z-xx] albo założenia [A-xx] (wskaźniki zasięgu to założenia [A-24]); usunięto niezweryfikowane zdanie ze scenariusza „Gwiazdy”; poprawiono tor Jowisza w „Dowodzie A” (licznik był 1/3, jest 3/3, zgodnie z lektorem); poprawiono oznaczenie przepisu (art. 29 nie ma ustępów – wcześniej błędnie „ust. 1”); kurs USD i art. 2, 29, 34–36 pr. aut. sprawdzone u źródła po zmianie środowiska. Link `theoardley.com/dl/…` zwraca 403, bo token pobierania wygasł / został usunięty z adresu – plik pobrano wcześniej (SHA-256 w AUDYT.md).

## 9. Pliki
- `raport/RAPORT.md`: ten dokument
- `raport/model.xlsx`: model z formułami (3 scenariusze)
- `raport/proby/<film>/`: `film.mp4`, `scenariusz.md` / `.json`, `napisy.srt`, `lektor.wav`, `timing.json`
- `raport/zrodla.md`, `raport/ZALOZENIA.md`, `raport/AUDYT.md`
- `src/`: pipeline (`make_video.py`, `akta.py`, `obraz.py`, `vidlib.py`, `tts_pl.py`), model
  (`model_finansowy.py`, `weryfikuj_model.py`, `wariant_limit_czasu.py`), eksport scenariuszy.
  Instrukcja: `src/README.md`.
- `kits/`: pobrane skille (niezaufane, nieuruchamiane). Nie wchodzą do repozytorium.
