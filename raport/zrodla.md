# Źródła i status weryfikacji

Data dostępu do wszystkich pozycji: **2026-12-10**, chyba że zaznaczono inaczej.

## Jak weryfikowano (ważne ograniczenie)

Na początku sieć tej sesji przepuszczała tylko wyszukiwarkę (WebSearch), a bezpośrednie pobieranie
stron było zablokowane. Dotyczy to support.google.com, eli.gov.pl, api.sejm.gov.pl, api.nbp.pl, huggingface.co,
obu stron ze skillami oraz polskich sklepów (błędy DNS albo HTTP 403 z proxy, zapisane w logu sesji).
Dlatego:

- **ZWERYFIKOWANE**: treść pochodzi ze strony pierwotnej (oficjalnej strony platformy, regulaminu
  sklepu, komunikatu wydawcy), widocznej w wynikach wyszukiwarki z cytatem, a do tego zgadza się
  z co najmniej jednym niezależnym źródłem.
  **Aktualizacja (po przejściu na środowisko „apps”):** eli.gov.pl, api.nbp.pl i support.google.com
  dało się już pobrać bezpośrednio. Z-01, Z-10 i Z-13 sprawdziłem więc u źródła. Strony nie otwierałem w całości, więc przed decyzją
  finansową warto ją otworzyć samemu (linki poniżej).
- **NIEPEWNE**: jedno źródło, źródło wtórne lub vendorowe, rozbieżność między źródłami albo brak daty.
- **BRAK ŹRÓDŁA**: nie znalazłem żadnego źródła. Twierdzenie jest założeniem albo zostało pominięte.

## A. YouTube: zasady i stawki

| Kod | Twierdzenie | Status | Źródło |
|---|---|---|---|
| Z-01 | 15.07.2025 YouTube przemianował zasadę „repetitious content” na „inauthentic content” i doprecyzował, że obejmuje ona treści masowo produkowane i powtarzalne (szablon z niewielkimi zmianami, treści łatwe do replikowania na skalę). Takie treści nie są monetyzowane. Nie jest to nowy zakaz publikacji. | ZWERYFIKOWANE (data 15 vs 16.07 i data ogłoszenia rozbieżne w mediach) | [YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en); [Plagiarism Today 8.07.2025](https://www.plagiarismtoday.com/2025/07/08/youtube-targets-inauthentic-content/); [Search Engine Journal](https://searchenginejournal.com/youtube-targets-mass-produced-content-in-monetization-update/550337/) Potwierdzone na stronie pierwotnej (PL), która dodaje: „treści wygenerowane przez AI przy użyciu ogólnych lub nieoryginalnych szablonów, które sprawiają wrażenie tworzonych masowo i nie zawierają oryginalnych, autentycznych spostrzeżeń ani opinii twórcy” nie kwalifikują się do zarabiania. Strona pierwotna: [YouTube Pomoc 1311392 (PL)](https://support.google.com/youtube/answer/1311392?hl=pl) |
| Z-02 | **Od 1.02.2027 przychód z reklam i subskrypcji w Shorts dostaje tylko kanał z ≥10 mln kwalifikowanych wyświetleń Shorts w ostatnich 90 dniach.** Kanał poniżej progu zostaje w YPP i zarabia na long-form. Udział w Shorts wraca automatycznie po ponownym przekroczeniu progu. | ZWERYFIKOWANE | [blog.youtube, 10.08.2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/); [YouTube Help 12504220](https://support.google.com/youtube/answer/12504220?hl=en) |
| Z-03 | Próg YPP (przychody z reklam): 1000 subskrypcji i 4000 publicznych godzin oglądania long-form w 12 mies. albo 10 mln wyświetleń Shorts w 90 dni. Godziny z Shorts Feed nie liczą się do 4000 h. Spełnienie progu nie oznacza automatycznego przyjęcia. | ZWERYFIKOWANE (stan na 2026) | [YouTube Help 72851](https://support.google.com/youtube/answer/72851?hl=en-gb); [vidIQ](https://vidiq.com/blog/post/monetize-youtube-guide/); [Tella](https://www.tella.com/blog/how-to-join-youtube-partner-program) |
| Z-03b | Niższy próg (fan funding / Shopping): 500 subskrypcji i 3000 h albo 3 mln wyświetleń Shorts. | NIEPEWNE (tylko źródła wtórne) | [vidIQ](https://vidiq.com/blog/post/monetize-youtube-guide/) |
| Z-04 | Od 1.02.2027 nowi kandydaci do YPP mają potrzebować 8000 h w 365 dni albo 20 mln wyświetleń Shorts w 90 dni. | NIEPEWNE (tylko źródła wtórne, a fragment oficjalnego bloga w wynikach tego nie zawierał) | [postfa.st](https://postfa.st/blog/youtube-monetization-requirements); [auditsocials](https://www.auditsocials.com/blog/youtube-partner-program-2027-shorts-revenue-entry-thresholds); [vidIQ](https://vidiq.com/blog/post/monetize-youtube-guide/) |
| Z-05 | Polska: RPM AdSense (cały YouTube, nie same Shorts) ok. 1,73 USD / 1000 wyświetleń (dane do 14.07.2026). Shorts w modelach przeciętnych: 0,03–0,07 USD / 1000. | NIEPEWNE (dane vendora, jedno źródło) | [Dynamoi – RPM PL](https://dynamoi.com/data/youtube-adsense-rpm/pl); [Dynamoi – Shorts vs long-form (PL)](https://dynamoi.com/pl/learn/youtube-music-promotion/youtube-shorts-rpm-vs-long-form-music-videos) |
| Z-06 | Shorts zarabiają 3–14% RPM long-form w niemal każdej niszy. RPM Shorts waha się od ok. 0,01 USD (Indie) do 0,33 USD (USA). Danych dla niszy religijnej nie znaleziono. | NIEPEWNE | [AIR Media-Tech – Shorts vs long-form](https://air.io/en/air-data-findings/youtube-shorts-rpm-vs-long-form-how-much-do-shorts-earn-in-2026); [AIR – Shorts RPM by country](https://air.io/en/monetization/what-rpm-can-you-expect-from-shorts-in-2026) |
| Z-07 | Twórcy zatrzymują 45% przypisanego im przychodu z puli Shorts. Pula jest dzielona proporcjonalnie do udziału w kwalifikowanych wyświetleniach. | ZWERYFIKOWANE | [YouTube Help 12504220](https://support.google.com/youtube/answer/12504220?hl=en); [CNBC 2022](https://www.cnbc.com/2022/09/20/youtube-will-share-revenue-with-shorts-creators-as-tiktok-surges.html) |
| Z-14 | Oznaczenie treści syntetycznych jest wymagane dla treści realistycznych. Treści wyraźnie nierealistyczne lub animowane są zwolnione. Przykładem obowiązku jest syntetyczny głos przypisujący komuś wypowiedź. Oznaczenie nie wpływa na zasięg ani monetyzację. | ZWERYFIKOWANE | [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en); [blog.youtube – disclosing AI content](https://blog.youtube/news-and-events/disclosing-ai-generated-content) |
| Z-14b | Etykieta dla treści fotorealistycznych przesuwa się w bardziej widoczne miejsce. | NIEPEWNE | [blog.youtube – improving AI labels (27.05.2026)](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/?pubDate=20260527) |

## B. Prawo autorskie do przekładów Biblii

| Kod | Twierdzenie | Status | Źródło |
|---|---|---|---|
| Z-11 | Tekst Biblii Tysiąclecia w serwisach online ma oznaczenie „wszelkie prawa zastrzeżone”. Wykorzystanie wymaga zgody Wydawnictwa Pallottinum (Poznań). Prawa do tekstu pozostały przy Pallottinum także po przyjęciu go do liturgii. | ZWERYFIKOWANE (nota wydawcy w kilku serwisach i opracowanie historyczne) | [biblia.deon.pl](https://biblia.deon.pl/menu.php?st_id=1); [btiv.biblia.pl](https://btiv.biblia.pl/menu.php?st_id=1); [dublin.jezuici.pl](https://dublin.jezuici.pl/tysiaclatka/wydanie.html) |
| Z-11b | Aplikacje mobilne korzystały z tekstu BT wyd. 4 i 5 za zgodą Pallottinum. | NIEPEWNE (2022) | [mobiRANK 2022](https://mobirank.pl/2022/05/15/biblia-w-aplikacji-mobilnej-na-androida-i-ios-a/) |
| Z-11c | Teksty Lekcjonarza (czytania mszalne) mają osobny status licencyjny. | BRAK ŹRÓDŁA (trzeba zapytać Pallottinum / KEP) | — |
| Z-12 | Oryginalny przekład ks. J. Wujka (1593/1599) jest w domenie publicznej (oznaczenia w Dolnośląskiej Bibliotece Cyfrowej). Tłumacz zmarł w 1597 r. | ZWERYFIKOWANE | [DBC Wrocław](https://dbc.wroc.pl/dlibra/publication/12216/edition/10757/content); [Wikipedia – Wujek Bible](https://en.wikipedia.org/wiki/Jakub_Wujek_Bible) |
| Z-12b | Status praw do współczesnych, uwspółcześnionych wydań Wujka (np. 1936, 1962) | NIEPEWNE (opracowania redakcyjne mogą być chronione) | jw. |
| Z-13 | Prawo cytatu: **art. 29** ustawy z 4.02.1994 r. o prawie autorskim i prawach pokrewnych (t.j. Dz.U. 2025 poz. 24). Przepis nie dzieli się na ustępy. Brzmienie: „Wolno przytaczać w utworach stanowiących samoistną całość urywki rozpowszechnionych utworów oraz rozpowszechnione utwory plastyczne, utwory fotograficzne lub drobne utwory w całości, w zakresie uzasadnionym celami cytatu, takimi jak wyjaśnianie, polemika, analiza krytyczna lub naukowa, nauczanie lub prawami gatunku twórczości.” Dalej art. 34 (obowiązek podania twórcy i źródła) i art. 35 (dozwolony użytek nie może naruszać normalnego korzystania z utworu). Zmiany po t.j. 2025: Dz.U. 2026 poz. 1296 (art. 22¹) i 1477 (art. 35¹). Żadna nie dotyczy art. 29, 34 ani 35. | ZWERYFIKOWANE (ELI, tekst PDF t.j. + akty zmieniające, 10.12.2026) | [ELI DU/1994/83](https://eli.gov.pl/api/acts/DU/1994/83); [ELI t.j. DU/2025/24 (PDF)](https://eli.gov.pl/api/acts/DU/2025/24/text.pdf); [ISAP WDU19940240083](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19940240083) |

## C. Afiliacja i sklep

| Kod | Twierdzenie | Status | Źródło |
|---|---|---|---|
| Z-08 | Księgarnia religijna **Izajasz**: 8% wartości netto zamówienia (bez wysyłki). Polecony klient jest „pamiętany” 12 miesięcy. Warunkiem prowizji jest cookie partnera w chwili zamówienia. | ZWERYFIKOWANE (strona i regulamin programu) | [pp.izajasz.pl](https://pp.izajasz.pl/); [regulamin](https://pp.izajasz.pl/regulamin.html) |
| Z-08b | **Familis** (księgarnia rodzinna z dewocjonaliami): 10% prowizji od zamówień poleconych znajomych, zakup minimum 30 zł. | NIEPEWNE (opis programu poleceń, warunki dla twórców niejasne) | [familis.pl](https://familis.pl/program-lojalnosciowy-familis-punkty-i-nagrody.htm) |
| Z-08c | **Tolle** 7%, **Gloria24** 2–8% (sieć ProPartner). | NIEPEWNE (niedatowany blog) | [blog „pieniądze to nie wszystko”](http://pieniadze-to-nie-wszystko.blogspot.com/p/z-kim-podjac-warto-wspoprace.html) |
| Z-08d | **Empik**: własny program dla influencerów (CPS/CPC). Awin (marka EMP): do 12%, cookie 30 dni. Tradedoubler: cookie 7 dni. | NIEPEWNE (sprzeczne dane o cookie) | [empik.com/program-partnerski](https://empik.com/program-partnerski); [Awin](https://ui.awin.com/merchant-profile/39924); [Tradedoubler](https://directory.tradedoubler.com/en/programs/289664-Empik) |
| Z-09 | Marża netto na koszulce POD rzadko przekracza 20–30 zł. | NIEPEWNE (jeden blog) | [streamhub.world](https://streamhub.world/pl/streamer-blog/monetization/5175-merchandise-for-streamers-how-to-launch-a-custom-t-shirt-and-apparel-store-witho/) |
| Z-09b | Warunki Cupsell / innych polskich POD | BRAK ŹRÓDŁA | — |

## D. Konkurencja

| Kod | Twierdzenie | Status | Źródło |
|---|---|---|---|
| Z-15 | Ranking Aleteia (04.2026): „Langusta na palmie” (o. A. Szustak) ok. 1 mln subskrypcji i ok. 650 mln wyświetleń. T. Samołyk ok. 120 tys., „Sowinsky Podcast” ok. 116 tys., „Ksiądz z osiedla” (ks. R. Główczyński) ok. 80 tys. na YT. | NIEPEWNE (jedno źródło, niespójna numeracja) | [Aleteia 10.04.2026](https://pl.aleteia.org/2026/04/10/kogo-sluchac-w-internecie-pierwszy-ranking-katolickich-influencerow/) |
| Z-16 | Badanie: 10 katolickich influencerów na TikToku, 1790 materiałów w roku liturgicznym 2024/25. Wyodrębniono 8 strategii (narracja, interakcja, budowanie wspólnoty, adaptacja trendów). | NIEPEWNE (abstrakt) | [Religions (MDPI) 17/5/568, 2026](https://www.mdpi.com/2077-1444/17/5/568/htm) |
| Z-17 | Polscy katoliccy influencerzy (Najka, T. Samołyk). Krytyka „mówienia tego, co publiczność chce słyszeć”. | NIEPEWNE | [Spider's Web](https://rozrywka.spidersweb.pl/katolicki-tiktok); [Notes from Poland 2.08.2024](https://notesfrompoland.com/2024/08/02/polands-catholic-influencers-spreading-the-faith-on-social-media/) |
| Z-17b | Aktualne zasięgi polskich kont katolickich na TikToku | BRAK ŹRÓDŁA (nie znalazłem rankingu 2026) | — |

## E. Inne

| Kod | Twierdzenie | Status | Źródło |
|---|---|---|---|
| Z-10 | Średni kurs USD, tabela A NBP nr 240/A/NBP/2026 z 10.12.2026: **4,0965 zł** (model przyjmuje 4,09, różnica 0,16%, bez wpływu na wnioski) | ZWERYFIKOWANE (API NBP) | [api.nbp.pl – USD](https://api.nbp.pl/api/exchangerates/rates/a/usd/?format=json) |
| Z-18 | Skille „case-file-story” i „ai-history-shorts”: pobrane z linków od Ciebie 2026-12-10 (SHA-256 w AUDYT.md); koszt ChatCut ~13 USD / film 76 s to deklaracja autora skilla | ZWERYFIKOWANE (pliki) / NIEPEWNE (koszt ChatCut) | https://bruce-case-story-file.pages.dev/case-file-story.skill ; https://theoardley.com/dl/ai-history-shorts.zip (link z tokenem, wygasa) |

## F. Źródła merytoryczne scenariuszy

| Kod | Twierdzenie (scenariusz) | Status | Źródło |
|---|---|---|---|
| S-01 | C.J. Humphreys, „The Star of Bethlehem – a Comet in 5 BC – and the Date of the Birth of Christ”, QJRAS 32 (1991) 389. Kroniki chińskie: obiekt widoczny ok. 70 dni wiosną 5 r. p.n.e. Część badaczy uważa, że to nowa, nie kometa. | ZWERYFIKOWANE | [ADS 1991QJRAS..32..389H](https://ui.adsabs.harvard.edu/abs/1991QJRAS..32..389H/abstract); [Scientific American](https://www.scientificamerican.com/article/was-the-star-of-bethlehem-really-a-comet/) |
| S-02 | Potrójna koniunkcja Jowisz–Saturn w Rybach w 7 r. p.n.e. (Kepler). | ZWERYFIKOWANE co do zdarzenia. Rok i dzieło Keplera (1606 vs 1614) NIEPEWNE. | [Britannica](https://www.britannica.com/print/article/63440); [Biblical Archaeology Society](https://www.biblicalarchaeology.org/daily/what-was-the-star-of-bethlehem/) |
| S-03 | Koniunkcja Jowisz–Wenus 17.06.2 r. p.n.e. (w Lwie, tarcze „stykały się”) | ZWERYFIKOWANE | [Indiana University](https://newsinfo.iu.edu/news-archive/1203.html); [Georgia Tech](https://astronomy.gatech.edu/Observatory/Star_of_Bethlehem_2020.pdf) |
| S-04 | Śmierć Heroda najpewniej w 4 r. p.n.e. (Józef Flawiusz, „Dawne dzieje Izraela” XVII). Część badaczy datuje ją na 1 r. p.n.e. | NIEPEWNE (wiedza powszechna, nie weryfikowana w tej sesji) | — |
| S-05 | Translacja relikwii św. Mikołaja z Miry do Bari: maj 1087 (przybycie 9.05.1087), wyprawa 47 żeglarzy z Bari | ZWERYFIKOWANE | [Fordham Medieval Sourcebook](https://sourcebooks.web.fordham.edu/basis/nicholas-bari.asp); [OCA](https://www.oca.org/FeastSaintsLife.asp?FSID=101336) |
| S-06 | Legenda o posagu trzech córek i burzy na morzu. Żywot Michała Archimandryty (IX w.), „Złota legenda” | NIEPEWNE (nie potwierdzono w tej sesji; w filmie podane jako „tradycja”) | — |
| S-07 | Cytaty biblijne (Mt 2,2; Mt 2,6; Mt 6,3) według Wujka, pisownia uwspółcześniona | NIEPEWNE (z pamięci; do porównania z wydaniem domeny publicznej przed publikacją) | Z-12 |
