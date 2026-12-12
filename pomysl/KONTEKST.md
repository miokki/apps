# Kontekst do klarowania pomysłu: kanał wideo (stan na 12.12.2026)

Plik zbiera to, co wiadomo po pierwszej sesji, w której robiliśmy audyt i test „kanału
biblijnego”. Jest punktem wyjścia do nowej rozmowy. Ma pomóc ustalić, **o co Ci naprawdę
chodzi**, a nie powtarzać tamtej analizy. Szczegóły są w `raport/` (patrz „Mapa plików” na końcu).

Oznaczenia: **[FAKT]** sprawdzone w źródle, **[ZAŁ.]** założenie, **[HIPOTEZA]** moje
przypuszczenie do potwierdzenia z Tobą, **[TWOJE SŁOWA]** to, co sam napisałeś.

---

## 1. Kim jesteś i jakie masz ograniczenia (istotne dla każdego pomysłu)

- Radca prawny w Warszawie: pełny etat i do tego własna kancelaria. Czas jest najrzadszym
  zasobem. W modelu przyjąłem realnie 4–6 h tygodniowo na projekt poboczny [ZAŁ.].
- Katolik. Pierwotny pomysł miał charakter szczerej ewangelizacji.
- Z Twoich notatek w Notion (meta-analiza z 9.12.2026; tu tylko jako informacja):
  - zauważyłeś u siebie „lejek pomysłów bez filtra”, ok. 19 inicjatyw, często z postów o
    kanałach „faceless”;
  - zalecenie, które wtedy padło: jeden aktywny projekt poboczny, 72 h kwarantanny dla nowych
    pomysłów, priorytet 2027 to zmiana pracy.

  Nowa sesja powinna to uwzględnić. Celem nie jest dopisanie kolejnego pomysłu do lejka, tylko
  wyklarowanie jednego i sprawdzenie go filtrem.

## 2. Pierwotne zlecenie (sesja 1)

[TWOJE SŁOWA, skrót] Kanał ewangelizacyjny na YouTube: najpierw Shorts, potem long-form,
docelowo Twoim głosem. Zarabianie przez YPP, afiliację (dewocjonalia, książki) i może własny
sklep (koszulki). Trzy formaty do oceny:

1. **„Akta”**: śledztwa w stylu Vox (Całun, cuda eucharystyczne, Piłat, gwiazda betlejemska);
2. **malowane animacje 2D**: historie biblijne, żywoty świętych;
3. **Ewangelia dnia z krótką refleksją**.

Zasady: bez twarzy Jezusa i Maryi generowanych przez AI; wszystko z wiarygodnymi źródłami.

Inspiracją były dwa „skille” z X:

- **case-file-story**: styl kolażu i akt sprawy (wycinanki, tablica dowodów, czerwone nitki,
  pieczątki, animacja „na dwójkach”);
- **ai-history-shorts**: krótkie historie z cel-shadingiem generowanym przez AI, workflow
  w płatnej aplikacji ChatCut.

## 3. Co zrobiliśmy i co wyszło

| Obszar | Wynik |
|---|---|
| Skille | Pobrane z Twoich linków i przeczytane w całości. Żadnego nie uruchomiłem: ai-history-shorts nie ma kodu, tylko instrukcję dla ChatCut (płatne kredyty, wg autora ok. 13 USD za film 76 s) [NIEPEWNE: deklaracja autora]. case-file-story wymaga globalnej instalacji i pobrań spoza audytu, a aligner działa tylko po angielsku. Szczegóły w `raport/AUDYT.md`. |
| Własny pipeline | `src/`: Python + ffmpeg, sceny opisane w JSON, napisy, muzyka generowana kodem, koszt 0 zł. Lektor zastępczy to espeak-ng, brzmi wyraźnie syntetycznie. |
| Filmy próbne | „Gwiazda betlejemska – akta sprawy” (103 s) i „Św. Mikołaj z Miry” (81 s), 1080×1920 (`raport/proby/`). Render ok. 7–8× dłuższy niż film (4 vCPU). |
| Fakty YouTube | Od 1.02.2027 przychód z reklam w Shorts tylko przy ≥10 mln wyświetleń Shorts w 90 dni [FAKT]. YPP: 1000 subskrypcji + 4000 h long-form [FAKT]. Treści masowe, szablonowe lub AI „bez oryginalnych spostrzeżeń twórcy” nie zarabiają, zasada „inauthentic content” od 15.07.2025 [FAKT]. Realistyczny syntetyczny głos wymaga oznaczenia, animacje są zwolnione [FAKT]. |
| Model finansowy (12 mies.) | Przychód 7 / 287 / 7 072 zł (pesymistycznie / bazowo / optymistycznie). Pełny plan to ok. 13,7 h/tydz. Wariant w limicie 5 h daje ok. 95 zł/rok. Zasięgi to założenia [ZAŁ.]. |
| Werdykt sesji 1 | „GO z warunkami” jako apostolat z limitem czasu, nie jako biznes. Najlepszy format: „Akta” (19/25). |

## 4. Co powiedziałeś po zobaczeniu wyników (12.12.2026)

[TWOJE SŁOWA] „Patrzę na tę konwersację i wyniki z boku i widzę, że miałem tu jakiś pomysł,
jakąś ideę, i chciałbym ją wyklarować. Nie potrafię tego zrobić.”

[TWOJE SŁOWA] Filmiki są fajne, ale:

- trzeba dopracować **warstwę wizualną i animacje**, żeby wszystko było **bardziej dynamiczne
  i dostosowane do dzisiejszego odbiorcy**;
- **głos**: lokalny generator AI (jeśli będzie legalny) albo **ElevenLabs**;
- **zamknięcie się w tematyce biblijno-ewangelicznej to nie to, o co Ci finalnie chodzi.**

Wniosek: tematyka biblijna była nośnikiem, nie istotą pomysłu. Istota jest jeszcze
nienazwana.

## 5. Hipotezy: czym może być „ten pomysł” (do sprawdzenia, nie do przyjęcia)

To tylko robocze tropy z tego, co widać w rozmowie. Pomocnik ma je weryfikować pytaniami,
a nie wybierać za Ciebie.

- **H1, format zamiast tematu.** Pociąga Cię forma „akt sprawy” lub śledztwa (dowody,
  poszlaki, werdykt „sprawa otwarta”) w dowolnym temacie: historia, zagadki, prawo, nauka,
  wiara jako jedna z serii.
- **H2, warsztat prawnika jako marka.** Ocenianie dowodów i rozkładanie spraw na czynniki pierwsze
  to Twoja przewaga. Kanał, który „sądzi” historie, mity i spory, z prawnikiem jako
  przewodnikiem, choćby niewidocznym.
- **H3, silnik produkcji.** Fascynuje Cię to, że można zbudować maszynę: skrypt, potem głos AI,
  potem animacja, potem gotowy film. Celem byłby wtedy system lub narzędzie, a nie konkretny
  kanał (dla siebie, dla klientów, jako usługa).
- **H4, przekaz wartości bez etykiety religijnej.** Chcesz mówić o sensie, prawdzie i dobru
  szerzej niż do „katolickiej niszy”, z wiarą obecną, ale nie jako szyld.
- **H5, dochód pasywny lub „ucieczka z etatu”.** Kanał jako sposób na niezależność
  finansową. To stoi w napięciu z danymi z sesji 1: małe zasięgi, Shorts bez przychodu.
- **H6, coś innego**, czego nie widać w tej rozmowie.

## 6. Ograniczenia i fakty, które każdy wariant musi przejść

- **Czas:** 4–6 h tygodniowo [ZAŁ.], dopóki trwa etat, kancelaria i zmiana pracy.
- **Zarabianie na YouTube:** Shorts praktycznie nie zarabiają poniżej 10 mln wyświetleń
  w 90 dni. Pieniądze daje long-form albo przychód spoza platformy [FAKT].
- **„Inauthentic content”:** pełna automatyzacja bez Twojej oryginalnej myśli i głosu grozi
  brakiem monetyzacji [FAKT]. „Silnik” musi zostawiać miejsce na autora.
- **Głos AI:**
  - realistyczny syntetyczny głos wymaga oznaczenia na YouTube [FAKT];
  - warunki komercyjne ElevenLabs (plan, licencja, klonowanie własnego głosu) trzeba
    sprawdzić [BRAK ŹRÓDŁA w sesji 1];
  - lokalne modele TTS mają różne licencje, często niekomercyjne [NIEPEWNE, do sprawdzenia
    per model];
  - klonować wolno tylko głos własny albo z pisemną zgodą.
- **Wizerunek radcy prawnego:** jeśli kanał łączy się z Twoją osobą lub zawodem, trzeba sprawdzić
  zasady etyki zawodowej, zwłaszcza dotyczące reklamy [niesprawdzone w sesji 1].
- **Dynamika wizualna:** obecny pipeline generuje proste grafiki proceduralne. „Nowoczesny”
  wygląd wymaga innego podejścia, na przykład:
  - biblioteki animacji (Remotion, Motion Canvas, After Effects);
  - generatorów obrazów lub wideo;
  - gotowych assetów.

  Każde z nich ma swój koszt, krzywą nauki i ryzyko „masowości”.

## 7. Otwarte pytania (lista startowa dla pomocnika)

1. Co dokładnie poczułeś, oglądając te filmy: co Cię zaciekawiło, a co rozczarowało?
2. Gdyby temat był dowolny, o czym chciałbyś zrobić pierwsze 10 filmów?
3. Co ma być efektem po roku: pieniądze, wpływ, marka osobista, umiejętność, narzędzie,
   apostolat?
4. Czy chcesz być rozpoznawalny (twarz, nazwisko), czy kanał ma być anonimowy?
5. Dla kogo to jest? Jeden konkretny widz: wiek, co ogląda, czego mu brakuje.
6. Co z wiarą: osobna seria, ukryta wartość, czy nie w tym projekcie?
7. Ile czasu i pieniędzy realnie dajesz w pierwszych 90 dniach?
8. Po czym poznasz, że warto iść dalej, a po czym, że trzeba skończyć?
9. Jak ten pomysł ma się do priorytetu 2027 (zmiana pracy) i do pozostałych z ok. 19 pomysłów?

## 8. Mapa plików (repo `miokki/apps`, gałąź `claude/clever-shannon-oex1z0`)

- `raport/RAPORT.md`: pełny raport sesji 1 (strona 1 to podsumowanie)
- `raport/model.xlsx`: model finansowy z formułami
- `raport/zrodla.md`: źródła ze statusami weryfikacji
- `raport/ZALOZENIA.md`: założenia A-xx
- `raport/AUDYT.md`: audyt obu skilli
- `raport/proby/`: dwa filmy próbne ze scenariuszami
- `src/`: pipeline wideo (opis w `src/README.md`)
- Notion: strona „Kanał biblijny (YT Shorts → long-form) — audyt, test i wycena” w bazie
  Dokumenty
