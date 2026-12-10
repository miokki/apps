# Założenia przyjęte samodzielnie

Zgodnie ze zleceniem nie zadawałem pytań. Każde miejsce, w którym czegoś brakowało, rozstrzygnąłem
założeniem i opisałem je poniżej.

## Organizacja pracy
- **A-01** Dokumenty zapisałem w repozytorium `miokki/apps` (katalog roboczy sesji): `./raport`, `./src`, `./kits`,
  na gałęzi `claude/clever-shannon-oex1z0`. Repozytorium zawiera też niezwiązany plik `source.json`,
  którego nie zmieniałem.
- **A-02** Skille: najpierw niedostępne (blokada sieci), potem pobrane z Twoich linków i zaudytowane (`AUDYT.md` 1a). Nie uruchomiłem żadnego (brak kodu / wymaga poprawek), więc wybrałem ścieżkę z własnym
  pipeline'em. Nie obchodziłem blokady przez mirrory.
- **A-03** Fakty weryfikowałem głównie przez wyszukiwarkę, bo bezpośrednie pobieranie stron było
  zablokowane. Gdy sesja przeszła na środowisko „apps”, Z-01, Z-10 i Z-13 sprawdziłem u źródła.
  Metodę opisuje `zrodla.md`.
- **A-04** Część prawna (prawo cytatu): router prawny wczytany. Art. 29, 34 i 35 pr. aut. sprawdziłem
  w ELI (t.j. Dz.U. 2025 poz. 24, zmiany z 2026 r. ich nie dotyczą). Licencji Pallottinum na BT i
  Lekcjonarz nie da się ustalić z przepisów, to kwestia umowy: BRAK ŹRÓDŁA, trzeba zapytać wydawcę.
- **A-05** Kontekst o Twoim kalendarzu i priorytetach (Notion: meta-analiza z 9.12.2026) traktuję jako
  informację o ograniczeniach czasowych, a nie jako polecenie. Szczegółów osobistych nie przepisuję
  do raportu.

## Produkcja filmów
- **A-10** Lektor: polski syntezator **espeak-ng** (lokalnie). Brzmi wyraźnie syntetycznie i jest
  wyłącznie ZASTĘPSTWEM. Każda klatka nosi plakietkę „GŁOS TYMCZASOWY: SYNTEZATOR”. Docelowe
  nagrania podasz przez `--voice-dir`, opis w `src/README.md`.
- **A-11** Muzyka to własna synteza (sinusy, wolne akordy) generowana w kodzie, więc nie ma
  problemu licencyjnego.
- **A-12** Cytaty biblijne w filmach pochodzą z przekładu ks. Wujka (domena publiczna) w pisowni
  uwspółcześnionej z pamięci modelu. **Przed publikacją porównaj je z wydaniem z domeny publicznej.**
- **A-13** Ani w filmach, ani w kodzie nie ma twarzy Jezusa, Maryi ani świętych. Używam symboli
  (gwiazda, żłób, mieszki, pastorał) i sylwetek widzianych od tyłu.
- **A-14** Format: 1080×1920, 30 kl./s, H.264 CRF 20, AAC 160 kb/s. Długość wynika z tekstu,
  wyszło 80–110 s. Shorts mogą dziś mieć do 3 min. Wersję pod TikTok/Reels warto docinać do 60–90 s.
- **A-15** Czas pracy człowieka na film (research, scenariusz, nagranie głosu) to szacunek. Zmierzyłem
  tylko czas maszyny i własny czas budowy pipeline'u (rozdz. 2.4 raportu).

## Model finansowy
- **A-20** Horyzont modelu to 12 miesięcy: grudzień 2026 – listopad 2027. Kwoty są przed PIT/ZUS.
  Nie modeluję formy opodatkowania, bo JDG jest zawieszona, a to osobna decyzja.
- **A-21** Shorts nie przynoszą przychodu z YPP, dopóki kanał nie ma 10 mln kwalifikowanych
  wyświetleń w 90 dni (Z-02). Model sprawdza ten warunek formułą.
- **A-22** Do YPP przyjmuję próg 4000 h i 1000 subskrypcji (Z-03), z miesiąc opóźnienia na
  akceptację. Gdyby dla nowych kanałów od 02.2027 obowiązywało 8000 h (Z-04, niepewne), wejście
  do YPP przesunie się. W wariancie optymistycznym nastąpi w 10. zamiast w 7. miesiącu
  (przychód 12 mies. −640 zł, policzone kodem). W bazowym i pesymistycznym nie nastąpi w ogóle
  w horyzoncie, tak samo jak przy 4000 h.
- **A-23** RPM long-form w wariancie bazowym to 1,73 USD (średnia PL dla całego YT, Z-05). Dla
  niszy religijnej może być niższy. Pesymistyczny 1,0 i optymistyczny 2,5 USD to założenia.
- **A-24** Wszystkie wskaźniki zasięgu (wyświetlenia na film, wzrost, konwersje do subskrypcji,
  CTR linków, konwersja zakupowa, koszyk) to **ZAŁOŻENIA**. Nie mam danych źródłowych dla polskiej
  niszy katolickiej. Każde z nich jest oznaczone w arkuszu `Zalozenia`.
- **A-25** Prowizję afiliacyjną przyjmuję 8% (Izajasz, Z-08), a w wariancie optymistycznym 10%.
- **A-26** Sklep to model print-on-demand (bez magazynu), marża 20–30 zł na zamówieniu (Z-09, niepewne).
- **A-27** Koszt alternatywny godziny to 150 zł. Służy wyłącznie do porównania i nie wchodzi
  do wyniku pieniężnego.
- **A-28** Godziny tygodniowo w modelu to średnia z 52 tygodni. Planujesz przerwę w okolicach
  czerwca 2027, więc realne obciążenie w aktywnych tygodniach będzie wyższe.

- **A-29** Realny budżet czasu przy etacie i kancelarii przyjmuję na **4–6 h tygodniowo**. Nie
  znam Twojego grafiku, więc to założenie oparte na kontekście z A-05. Wariant „limit czasu”
  (`src/wariant_limit_czasu.py`): 1 Short tygodniowo, 1 film long-form co 2 miesiące, admin 2 h
  miesięcznie. Daje to 4,85 h/tydz., ok. 145 tys. wyświetleń Shorts, 321 subskrypcji i 95 zł
  przychodu w 12 mies. (policzone kodem).

## Kalendarz
- **A-30** Okres adwentu 2026 już trwa. Serię nazwałem „Adwent → Objawienie”, a gwiazda betlejemska
  wypada na Uroczystość Objawienia Pańskiego (6.01.2027).
