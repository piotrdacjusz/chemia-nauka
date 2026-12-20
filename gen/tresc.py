"""Treść rozdziałów podręcznika chemii (ULT, sem. 1, dr Jaworska)."""

def kroki(n, nazwa, podpisy):
    """podpisy: lista dla k0..k(n-1) + ostatni dla całości"""
    pl = [f"{nazwa}-k{i}.svg" for i in range(n)] + [f"{nazwa}-calosc.svg"]
    return list(zip(pl, podpisy))


ROZDZIALY = [
dict(
 id="r1", tytul="1. Typ wiązania z różnicy elektroujemności",
 problem="Masz listę substancji (np. metal, tlenek, cząsteczkę dwuatomową) i trzeba powiedzieć, jakie w niej jest wiązanie: jonowe, kowalencyjne (spolaryzowane albo nie) czy metaliczne. Uzasadnienie to liczba: różnica elektroujemności Δχ.",
 teoria="""<p><b>Elektroujemność χ</b> to siła, z jaką atom w wiązaniu ściąga do siebie wspólną parę elektronów. Rośnie w prawo w okresie i w górę w grupie; najwyższą ma fluor (3,98). Wartości bierzesz z tabeli (skala Paulinga), nie liczysz ich.</p>
<p>Dla każdego wiązania A–B liczysz <b>Δχ = |χA − χB|</b>, zawsze większa minus mniejsza. Wynik porównujesz z progami z zajęć. W cząsteczce z kilkoma atomami liczysz Δχ dla wiązania, czyli pary atomów, które naprawdę są połączone (w CO₂: C–O, w H₂S: H–S).</p>
<p>Czysty metal (Cu, Fe, Na) to osobny przypadek: dodatnie rdzenie atomów w chmurze wspólnych elektronów. Tu nie ma czego odejmować, wiązanie jest <b>metaliczne</b>.</p>
<table class="tab"><tr><th>H</th><td>2,20</td><th>C</th><td>2,55</td><th>N</th><td>3,04</td><th>O</th><td>3,44</td></tr>
<tr><th>F</th><td>3,98</td><th>Na</th><td>0,93</td><th>Mg</th><td>1,31</td><th>Al</th><td>1,61</td></tr>
<tr><th>Si</th><td>1,90</td><th>P</th><td>2,19</td><th>S</th><td>2,58</td><th>Cl</th><td>3,16</td></tr>
<tr><th>K</th><td>0,82</td><th>Ca</th><td>1,00</td><th>Se</th><td>2,55</td><th>Br</th><td>2,96</td></tr>
<tr><th>Li</th><td>0,98</td><th>Ag</th><td>1,93</td><th>Cu</th><td>1,90</td><th>I</th><td>2,66</td></tr></table>
<p class="mala">Na slajdzie z ćwiczeń azot ma 3,00, w tabeli Paulinga 3,04. Wynik się od tego nie zmienia.</p>""",
 zapamietaj="<ul><li>Δχ &lt; 0,4 → kowalencyjne <b>niespolaryzowane</b></li><li>0,4 ≤ Δχ ≤ 1,7 → kowalencyjne <b>spolaryzowane</b></li><li>Δχ &gt; 1,7 → <b>jonowe</b></li><li>czysty metal → <b>metaliczne</b>, bez liczenia</li></ul>",
 przyklad="Jakie wiązanie jest w HBr?",
 kroki=kroki(4, "r1", [
  "<b>Dane.</b> Para H–Br, oś elektroujemności i progi typów wiązań.",
  "<b>Krok 1.</b> Z tabeli: χ(H) = 2,20, χ(Br) = 2,96.",
  "<b>Krok 2.</b> Δχ = 2,96 − 2,20 = 0,76.",
  "<b>Krok 3.</b> 0,76 leży między 0,4 a 1,7, więc wiązanie kowalencyjne spolaryzowane. Para elektronów jest przesunięta do bromu: na nim δ⁻, na wodorze δ⁺.",
  "<b>Gotowe.</b>"]),
 po_krokach="""<p>Ta sama procedura dla innych substancji:</p><figure class="krok calosc"><img src="rys/r1-przyklady.svg" alt="przykłady Δχ"></figure>
<ul class="bl"><li>Mg: metal, wiązanie metaliczne.</li><li>NaF: 3,98 − 0,93 = 3,05, jonowe.</li><li>CaO: 3,44 − 1,00 = 2,44, jonowe.</li><li>HBr: 0,76, kowalencyjne spolaryzowane.</li><li>CH₄ (wiązanie C–H): 2,55 − 2,20 = 0,35, kowalencyjne niespolaryzowane, choć atomy są różne.</li><li>I₂: 2,66 − 2,66 = 0, kowalencyjne niespolaryzowane.</li></ul>""",
 bledy=["Różne atomy = automatycznie spolaryzowane. Nie: decyduje liczba. C–H ma 0,35, czyli poniżej progu 0,4.",
        "Liczenie Δχ dla czystego metalu. W Cu czy Ag wszystkie atomy są takie same, a wiązanie jest metaliczne, nie kowalencyjne.",
        "Ujemne Δχ. Zawsze większa minus mniejsza.",
        "Mylenie wiązania z cząsteczką: CO₂ ma wiązania spolaryzowane, a cała cząsteczka jest niepolarna. To pytanie z rozdziału 3.",
        "Sam wynik bez uzasadnienia. Prowadząca chce zapisu: Δχ = … − … = …, więc wiązanie …"],
 zadanie=("Określ typ wiązania i uzasadnij liczbą: Al, LiF, HI, O₂, SiO₂ (wiązanie Si–O), CCl₄ (wiązanie C–Cl).",
          "Al: metal, metaliczne · LiF: 3,98 − 0,98 = 3,00, jonowe · HI: 2,66 − 2,20 = 0,46, kowalencyjne spolaryzowane · O₂: 0, kowalencyjne niespolaryzowane · Si–O: 3,44 − 1,90 = 1,54, kowalencyjne spolaryzowane · C–Cl: 3,16 − 2,55 = 0,61, kowalencyjne spolaryzowane"),
 wideo="c2"),
dict(
 id="r2", tytul="2. Jony z układu okresowego i wzór związku",
 problem="Masz dwa pierwiastki, np. metal i niemetal. Trzeba podać, jakie jony tworzą, i zapisać wzór związku, który z nich powstaje.",
 teoria="""<p>Atom dąży do oktetu, czyli 8 elektronów na ostatniej powłoce (wodór do 2). Metal z lewej strony układu ma ich mało, więc łatwiej mu je <b>oddać</b>: powstaje kation (+). Niemetal z prawej ma ich dużo, więc <b>przyjmuje</b> brakujące: powstaje anion (−). Ładunek odczytujesz z numeru grupy. Liczba protonów się nie zmienia, zmienia się tylko liczba elektronów.</p>
<p>Związek jako całość jest obojętny: suma ładunków jonów = 0. Bierzesz najmniejsze całkowite liczby jonów, które to dają. Skrót „na krzyż”: ładunek jednego jonu staje się indeksem drugiego (Al³⁺ i O²⁻ → Al₂O₃), a potem skracasz, jeśli się da (Ca²⁺ i O²⁻ → Ca₂O₂ → CaO).</p>""",
 zapamietaj="<ul><li>grupa 1 → +1, grupa 2 → +2, grupa 13 → +3</li><li>grupa 15 → −3, grupa 16 → −2, grupa 17 → −1</li><li>suma ładunków = 0, najmniejsze liczby</li><li>indeks dolny = ile jonów danego rodzaju</li></ul>",
 przyklad="Jakie jony tworzą wapń i fluor? Jaki jest wzór związku?",
 kroki=kroki(5, "r2", [
  "<b>Dane.</b> Fragment układu okresowego z numerami grup.",
  "<b>Krok 1.</b> Pod grupami: ładunek jonu, który pierwiastek z tej grupy zwykle tworzy.",
  "<b>Krok 2.</b> Wapń leży w grupie 2: oddaje 2 elektrony i staje się Ca²⁺.",
  "<b>Krok 3.</b> Fluor leży w grupie 17: brakuje mu 1 elektronu do oktetu, przyjmuje go i staje się F⁻.",
  "<b>Krok 4.</b> Jeden Ca²⁺ (+2) równoważą dwa F⁻ (2 · −1). Suma 0, wzór CaF₂.",
  "<b>Gotowe.</b>"]),
 po_krokach="<p>Drugi przykład, lit i azot: Li (grupa 1) → Li⁺, N (grupa 15) → N³⁻. Trzy Li⁺ dają +3, jeden N³⁻ daje −3, wzór Li₃N.</p>",
 bledy=["Ładunek wpisany jako indeks tego samego pierwiastka (Ca₂F). Na krzyż: ładunek wapnia idzie do fluoru.",
        "Brak skrócenia: Mg₂O₂ zamiast MgO.",
        "Zmiana indeksów w jonie wieloatomowym (SO₄²⁻, NO₃⁻, OH⁻) przy bilansowaniu. Tych indeksów się nie rusza; gdy jonów jest więcej, bierze się nawias: Mg(OH)₂.",
        "Mylenie grupy z okresem. Ładunek wynika z grupy (kolumny), nie z wiersza."],
 zadanie=("Podaj jony i wzór związku: a) Na i N, b) Mg i Br, c) Al i S.",
          "a) Na⁺, N³⁻ → Na₃N · b) Mg²⁺, Br⁻ → MgBr₂ · c) Al³⁺, S²⁻ → Al₂S₃ (2 · 3 = 6 i 3 · 2 = 6)"),
 wideo="c1"),
dict(
 id="r3", tytul="3. Polarność cząsteczki: wiązania i geometria",
 problem="Dla cząsteczki (np. H₂O, CO₂, NH₃) trzeba policzyć Δχ wiązań, powiedzieć, czy są spolaryzowane, i rozstrzygnąć, czy cała cząsteczka jest polarna. Na ćwiczeniach do odpowiedzi dochodził rysunek kształtu cząsteczki.",
 teoria="""<p>Wiązanie spolaryzowane to mały dipol: strzałka od δ⁺ do δ⁻, czyli do atomu bardziej elektroujemnego. Cząsteczka jest polarna, gdy <b>suma</b> tych strzałek nie wynosi zero. Czy się znoszą, mówi kształt cząsteczki.</p>
<p>Kształt bierzesz z liczby par elektronów wokół atomu centralnego (model VSEPR): pary się odpychają i rozchodzą jak najdalej. Liczysz wiązania i <b>wolne pary</b>. Wolnej pary nie widać w kształcie, ale ona odpycha wiązania i robi z płaskiej cząsteczki piramidę albo kątową.</p>
<p>Wolne pary atomu centralnego: elektrony walencyjne (numer grupy minus 10 dla grup 13–17) minus te zużyte na wiązania, podzielone przez 2. Azot i fosfor (grupa 15) mają 5: przy trzech wiązaniach zostaje jedna wolna para.</p>""",
 teoria_rys=("geometrie.svg", "Najczęstsze kształty z zajęć"),
 zapamietaj="<ol><li>Δχ każdego rodzaju wiązania → spolaryzowane czy nie</li><li>wiązania niespolaryzowane → cząsteczka niepolarna, koniec</li><li>wiązania spolaryzowane → kształt: symetryczny (liniowy, płaski trójkąt, tetraedr z jednakowymi atomami) → niepolarna; kątowy albo piramida → polarna</li></ol>",
 przyklad="Cząsteczka PCl₃ (trichlorek fosforu). Czy jest polarna?",
 kroki=kroki(5, "r3", [
  "<b>Dane.</b> Fosfor w środku, trzy atomy chloru. P ma 5 elektronów walencyjnych (grupa 15), Cl ma 7 (grupa 17).",
  "<b>Krok 1.</b> Trzy wiązania P–Cl. Każdy Cl ma jeszcze 3 wolne pary, razem 8 elektronów wokół niego.",
  "<b>Krok 2.</b> P zużył 3 z 5 elektronów na wiązania. Zostały 2, czyli jedna wolna para.",
  "<b>Krok 3.</b> Wokół P są 4 pary (3 wiązania + 1 wolna). Rozchodzą się jak w tetraedrze, ale jeden róg zajmuje wolna para, więc kształt to piramida trygonalna.",
  "<b>Krok 4.</b> Δχ(P–Cl) = 3,16 − 2,19 = 0,97, wiązania spolaryzowane, δ⁻ na chlorach. Wszystkie dipole ciągną w dół, do podstawy piramidy, i się nie znoszą.",
  "<b>Gotowe.</b> PCl₃: wiązania kowalencyjne spolaryzowane, cząsteczka polarna."]),
 po_krokach="<p>Dla porównania BCl₃: bor ma 3 elektrony walencyjne, wszystkie idą na wiązania, wolnej pary brak. Kształt płaski trójkąt (120°), trzy jednakowe dipole się znoszą, cząsteczka niepolarna, choć wiązania B–Cl są spolaryzowane (Δχ = 3,16 − 2,04 = 1,12).</p>",
 bledy=["Spolaryzowane wiązania = polarna cząsteczka. Prowadząca: „to, że związek ma polarne wiązania, nie musi oznaczać, że cała cząsteczka jest polarna” (CO₂, CH₄, BCl₃).",
        "Pominięcie wolnej pary. Bez niej NH₃ czy PCl₃ wychodzą płaskie i niepolarne, a są piramidami i są polarne.",
        "Rysowanie H₂O w linii (H–O–H prosto). Woda jest kątowa, 104,5°, przez dwie wolne pary tlenu.",
        "Strzałka dipola w złą stronę. Grot do atomu bardziej elektroujemnego (δ⁻), kreska przy δ⁺.",
        "Brak rysunku przy odpowiedzi „polarna/niepolarna”. Rysunek kształtu jest uzasadnieniem."],
 zadanie=("Dla CCl₄ i CHCl₃ policz Δχ wiązań, określ ich polaryzację i polarność całej cząsteczki. Narysuj kształt.",
          "CCl₄: C–Cl 3,16 − 2,55 = 0,61, spolaryzowane; tetraedr z czterema jednakowymi wiązaniami, dipole się znoszą → niepolarna. CHCl₃: C–Cl 0,61 spolaryzowane, C–H 0,35 niespolaryzowane; tetraedr, ale jeden róg inny niż pozostałe, dipole się nie znoszą → polarna."),
 wideo="c3"),
dict(
 id="r4", tytul="4. Oddziaływania między cząsteczkami",
 problem="Dlaczego woda wrze w 100 °C, a podobny siarkowodór H₂S jest gazem? Dlaczego materiał budowlany pęka tam, gdzie pęka? Odpowiedź leży w słabych siłach między cząsteczkami, nie w wiązaniach wewnątrz nich.",
 teoria="""<p>Wiązania <b>pierwszego rzędu</b> (jonowe, kowalencyjne, koordynacyjne, metaliczne) trzymają atomy w cząsteczce. Wiązania <b>drugiego rzędu</b> trzymają cząsteczki przy sobie. Są dużo słabsze i to one zwykle pękają pierwsze. Prowadząca: o wytrzymałości materiału decydują właśnie te słabsze (wyjątek: polimery, gdzie suma oddziaływań drugiego rzędu jest wielka).</p>
<p><b>Wiązanie wodorowe</b>: wodór związany z F, O albo N (δ⁺) przyciąga wolną parę takiego atomu w sąsiedniej cząsteczce. Najsilniejsze z drugiego rzędu; dzięki niemu woda ma wysoką temperaturę wrzenia.</p>
<p><b>Dipol–dipol</b>: przyciąganie cząsteczek polarnych, biegun δ⁺ do δ⁻. <b>Siły dyspersyjne Londona</b>: chwilowe przesunięcia chmury elektronowej tworzą chwilowe dipole. Działają między wszystkimi cząsteczkami, także niepolarnymi, i rosną z wielkością cząsteczki.</p>
<p>„Podobne rozpuszcza podobne”: substancje polarne i jonowe rozpuszczają się w wodzie (sól, cukier), niepolarne nie (olej, piasek SiO₂ jako kryształ kowalencyjny).</p>""",
 zapamietaj="<ul><li>1. rząd: w cząsteczce · 2. rząd: między cząsteczkami</li><li>wodorowe: H przy F, O, N + wolna para sąsiada</li><li>Londona: zawsze, wszędzie</li><li>symetria może zerować polarność (CO₂, μ = 0)</li></ul>",
 przyklad="Wiązanie wodorowe między dwiema cząsteczkami wody.",
 kroki=kroki(3, "r4", [
  "<b>Dane.</b> Dwie cząsteczki wody.",
  "<b>Krok 1.</b> Tlen jest dużo bardziej elektroujemny (Δχ = 1,24): na O jest δ⁻, na wodorach δ⁺.",
  "<b>Krok 2.</b> Wodór jednej cząsteczki (δ⁺) przyciąga wolną parę tlenu drugiej (δ⁻). Kropkowana linia to wiązanie wodorowe.",
  "<b>Gotowe.</b>"]),
 bledy=["Wiązanie wodorowe wewnątrz cząsteczki wody. Wewnątrz są wiązania kowalencyjne O–H; wodorowe jest między cząsteczkami.",
        "Wiązanie wodorowe przy każdym wodorze. Tylko przy H związanym z F, O lub N; w CH₄ go nie ma.",
        "Niepolarne cząsteczki niczym się nie przyciągają. Przyciągają się siłami Londona."],
 zadanie=("Która substancja ma wyższą temperaturę wrzenia: H₂O czy H₂S? Uzasadnij jednym zdaniem.",
          "H₂O: między jej cząsteczkami są wiązania wodorowe (H przy O), a w H₂S nie (siarka ma za małą elektroujemność, Δχ(H–S) = 0,38), więc wodę trudniej rozdzielić."),
 wideo="c4"),
dict(
 id="r5", tytul="5. Budowa atomu: protony, neutrony, elektrony",
 problem="Dany jest zapis nuklidu albo jonu z liczbą masową i atomową. Trzeba podać liczbę protonów, neutronów i elektronów. To było w pracy domowej 1.",
 teoria="""<p>Atom ma jądro (protony + i neutrony bez ładunku, prawie cała masa) i elektrony (−) dookoła. Zapis: <b>A</b> u góry po lewej (liczba masowa = protony + neutrony), <b>Z</b> u dołu po lewej (liczba atomowa = protony), ładunek jonu u góry po prawej.</p>
<p><b>Izotopy</b> to atomy tego samego pierwiastka (to samo Z) z różną liczbą neutronów, np. chlor-35 i chlor-37 (18 i 20 neutronów). Jon powstaje przez zmianę liczby elektronów: kation oddał, anion przyjął. Jądro się nie zmienia.</p>""",
 zapamietaj="<ul><li>p = Z</li><li>n = A − Z</li><li>e = Z − ładunek (dla 3+ odejmij 3, dla 2− dodaj 2)</li></ul>",
 przyklad="Ile protonów, neutronów i elektronów ma jon glinu Al³⁺ o A = 27, Z = 13?",
 kroki=kroki(4, "r5", [
  "<b>Dane.</b> Zapis jonu glinu.",
  "<b>Krok 1.</b> Protony: tyle, ile wynosi Z, czyli 13.",
  "<b>Krok 2.</b> Neutrony: A − Z = 27 − 13 = 14.",
  "<b>Krok 3.</b> Elektrony: atom obojętny miałby 13; 3+ znaczy, że oddał 3, zostaje 10.",
  "<b>Gotowe.</b>"]),
 bledy=["Liczenie elektronów jonu jak atomu obojętnego (Al³⁺ z 13 elektronami).",
        "Odwrotny znak: przy anionie elektronów jest więcej niż protonów (O²⁻: 8 p, 10 e).",
        "Neutrony = A. Neutrony to A − Z."],
 zadanie=("Podaj liczbę protonów, neutronów i elektronów jonu z rysunku. <img src=\"rys/z5-br.svg\" alt=\"jon bromu\" style=\"width:160px;margin:6px auto\">",
          "p = 35, n = 80 − 35 = 45, e = 35 + 1 = 36"),
 wideo="c5"),
dict(
 id="r6", tytul="6. Konfiguracja elektronowa",
 problem="Trzeba rozpisać elektrony atomu na powłoki (K, L, M, N) i podpowłoki (1s² 2s² 2p⁶…) i z tego odczytać elektrony walencyjne, okres i grupę.",
 teoria="""<p>Elektrony zapełniają powłoki od najbliższej jądra: K (maks. 2), L (8), M (do 18, ale dla Z ≤ 20 po 8 elektronach zaczyna się N). Podpowłoki: s mieści 2, p mieści 6, d mieści 10. Kolejność zapełniania: 1s 2s 2p 3s 3p 4s 3d…</p>
<p>Każda kratka (orbital) mieści 2 elektrony o przeciwnych spinach (zakaz Pauliego). W podpowłoce p elektrony najpierw wchodzą po jednym do każdej kratki, dopiero potem w pary (reguła Hunda).</p>
<p>Liczba powłok = numer okresu. Elektrony z ostatniej powłoki to walencyjne; w grupach 1–2 ich liczba = numer grupy, w grupach 13–18 = numer grupy minus 10.</p>""",
 zapamietaj="<ul><li>K 2 · L 8 · M 8 (dla Z ≤ 20) · N reszta</li><li>s² p⁶ d¹⁰</li><li>okres = liczba powłok, walencyjne = ostatnia powłoka</li></ul>",
 przyklad="Konfiguracja siarki, Z = 16.",
 kroki=kroki(5, "r6", [
  "<b>Dane.</b> Jądro z 16 protonami i trzy powłoki do zapełnienia, bo 16 elektronów.",
  "<b>Krok 1.</b> Powłoka K: 2 elektrony, zostaje 14.",
  "<b>Krok 2.</b> Powłoka L: 8 elektronów, zostaje 6.",
  "<b>Krok 3.</b> Powłoka M: pozostałe 6. To elektrony walencyjne; trzy powłoki = okres 3, 6 walencyjnych = grupa 16.",
  "<b>Krok 4.</b> Ten sam podział na podpowłoki. W 3p są 4 elektrony: jedna kratka z parą, dwie z pojedynczymi.",
  "<b>Gotowe.</b> S: K2 L8 M6, 1s² 2s² 2p⁶ 3s² 3p⁴."]),
 bledy=["Wpisanie 18 elektronów na M przy potasie i wapniu. Dla Z ≤ 20 M ma 8, reszta idzie na N (Ca: 2, 8, 8, 2).",
        "Pary w 3p od razu (↑↓ ↑↓ pusta). Najpierw po jednym w każdej kratce.",
        "Suma wykładników ≠ Z. Zawsze dodaj na koniec: 2+2+6+2+4 = 16."],
 zadanie=("Rozpisz wapń (Z = 20) na powłoki i podpowłoki. Ile ma elektronów walencyjnych?",
          "K2 L8 M8 N2 · 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² · 2 elektrony walencyjne, okres 4, grupa 2"),
 wideo="c6"),
dict(
 id="r7", tytul="7. Układ okresowy i trendy",
 problem="Bez liczenia trzeba porównać pierwiastki: który jest bardziej elektroujemny, który ma większy promień, który jest bardziej metaliczny. To typowe pytanie ABCD.",
 teoria="""<p>Mendelejew (1869) ułożył pierwiastki tak, że w kolumnach (grupach) leżą podobne. Okres = wiersz = liczba powłok. Metale po lewej i w środku, niemetale w prawym górnym rogu, gazy szlachetne w grupie 18.</p>
<p>W prawo w okresie rośnie ładunek jądra przy tej samej liczbie powłok: jądro mocniej trzyma elektrony, atom się kurczy, rośnie elektroujemność i energia jonizacji. W dół grupy dochodzą powłoki: atom rośnie, elektrony walencyjne są dalej i łatwiej je oddać, więc rośnie metaliczność.</p>""",
 zapamietaj="<ul><li>elektroujemność: → i ↑ (max F)</li><li>promień i metaliczność: ← i ↓</li><li>tablica na egzaminie tylko przy pytaniach „który to pierwiastek”</li></ul>",
 przyklad="Gdzie rosną elektroujemność i promień atomu.",
 kroki=kroki(3, "r7", [
  "<b>Dane.</b> Kształt układu okresowego, 7 okresów i 18 grup.",
  "<b>Krok 1.</b> Elektroujemność rośnie w prawo i w górę. Maksimum: fluor.",
  "<b>Krok 2.</b> Promień atomu i charakter metaliczny rosną w przeciwną stronę: w lewo i w dół.",
  "<b>Gotowe.</b>"]),
 bledy=["Gazy szlachetne jako „najbardziej elektroujemne”, bo leżą najdalej w prawo. Skala Paulinga zwykle ich nie obejmuje; maksimum to fluor.",
        "Większe Z = większy atom. W okresie jest odwrotnie: w prawo atom maleje."],
 zadanie=("Ułóż od najmniejszej do największej elektroujemności: Cl, Na, S, Mg. Który z nich ma największy promień?",
          "Na &lt; Mg &lt; S &lt; Cl (0,93 · 1,31 · 2,58 · 3,16). Największy promień: Na."),
 wideo="c7"),
dict(
 id="r8", tytul="8. Reakcje i bilansowanie równań",
 problem="Dane jest równanie bez współczynników. Trzeba je uzgodnić tak, żeby po obu stronach było tyle samo atomów każdego pierwiastka, i umieć nazwać typ reakcji.",
 teoria="""<p>Masa się nie zmienia (prawo zachowania masy), więc atomy tylko przechodzą z miejsca na miejsce. Uzgadniasz <b>współczynniki</b> (liczby przed wzorem), nigdy indeksów, bo zmiana indeksu to inna substancja.</p>
<p>Typy z wykładu, na przykładach z budowy: <b>synteza</b> CaO + H₂O → Ca(OH)₂ (gaszenie wapna), <b>analiza</b> CaCO₃ → CaO + CO₂ (prażenie wapienia), <b>wymiana pojedyncza</b> Zn + 2HCl → ZnCl₂ + H₂, <b>zobojętnianie</b> H⁺ + OH⁻ → H₂O, <b>wytrącanie</b> Ag⁺ + Cl⁻ → AgCl↓ (test na chlorki w wodzie zarobowej), <b>karbonatyzacja</b> Ca(OH)₂ + CO₂ → CaCO₃ + H₂O (spadek pH betonu, otulina przestaje chronić zbrojenie). Egzotermiczna oddaje ciepło (ΔH &lt; 0), endotermiczna pobiera (ΔH &gt; 0). Jedna reakcja bywa kilku typów naraz.</p>""",
 zapamietaj="<ol><li>najpierw pierwiastek, który występuje w jednym związku po każdej stronie</li><li>wodór</li><li>tlen na końcu</li><li>sprawdź każdy pierwiastek</li></ol>",
 przyklad="Spalanie propanu (gaz z butli na budowie): C₃H₈ + O₂ → CO₂ + H₂O.",
 kroki=kroki(5, "r8", [
  "<b>Dane.</b> Równanie bez współczynników i tabela atomów: po lewej 3 C i 8 H.",
  "<b>Krok 1.</b> Węgiel: po lewej 3, więc 3CO₂.",
  "<b>Krok 2.</b> Wodór: po lewej 8, w H₂O są 2, więc 4H₂O.",
  "<b>Krok 3.</b> Tlen po prawej: 3 · 2 + 4 · 1 = 10. Po lewej O₂, więc 5O₂.",
  "<b>Krok 4.</b> Równanie uzgodnione.",
  "<b>Gotowe.</b>"]),
 bledy=["Zmiana indeksu zamiast współczynnika (H₂O₂ zamiast 2H₂O).",
        "Liczenie tlenu tylko w jednym związku po prawej. Tu był i w CO₂, i w H₂O.",
        "Ułamek na końcu: gdy wychodzi 3,5O₂, pomnóż całe równanie przez 2."],
 zadanie=("Uzgodnij: Al + HCl → AlCl₃ + H₂. Jaki to typ reakcji?",
          "2Al + 6HCl → 2AlCl₃ + 3H₂ · wymiana pojedyncza (metal wypiera wodór z kwasu)"),
 wideo="c8"),
dict(
 id="r9", tytul="9. Mol, masa molowa, objętość molowa",
 problem="Ile gazu wydzieli się z danej masy substratu? Ile gramów produktu powstanie? Przejście masa → mole → mole → masa albo objętość to rdzeń zadań obliczeniowych na kolokwium.",
 teoria="""<p><b>Mol</b> to 6,02 · 10²³ drobin (liczba Avogadra). <b>Masa molowa M</b> to masa jednego mola w g/mol: suma mas atomowych z układu okresowego (H 1, C 12, N 14, O 16, Ca 40, Cl 35,5). <b>Objętość molowa</b> gazu w warunkach normalnych (0 °C, 1013,25 hPa) wynosi 22,4 dm³/mol.</p>
<p>Współczynniki w równaniu mówią, w jakim stosunku <b>moli</b> reagują substancje, nie gramów. Dlatego masę zawsze najpierw zamieniasz na mole.</p>""",
 zapamietaj="<ul><li>n = m / M</li><li>N = n · Nₐ, Nₐ = 6,02 · 10²³ mol⁻¹</li><li>V = n · 22,4 dm³ (w. n.)</li><li>proporcję robisz na molach</li></ul>",
 przyklad="Prażenie wapienia: ile dm³ CO₂ (warunki normalne) powstaje z 50 g CaCO₃?",
 kroki=kroki(5, "r9", [
  "<b>Dane.</b> Równanie, masa substratu i pytanie o objętość gazu.",
  "<b>Krok 1.</b> Masa molowa CaCO₃: 40 + 12 + 3 · 16 = 100 g/mol.",
  "<b>Krok 2.</b> Liczba moli: 50 g / 100 g/mol = 0,5 mol.",
  "<b>Krok 3.</b> Z równania: 1 mol CaCO₃ daje 1 mol CO₂, więc CO₂ też 0,5 mol.",
  "<b>Krok 4.</b> Objętość: 0,5 · 22,4 = 11,2 dm³.",
  "<b>Gotowe.</b> 11,2 dm³ CO₂."]),
 bledy=["Proporcja na gramach zamiast na molach.",
        "Zapomniany współczynnik w masie molowej: CaCO₃ ma 3 tleny, 3 · 16 = 48.",
        "22,4 dm³ dla cieczy albo ciała stałego. Tylko dla gazów i tylko w warunkach normalnych."],
 zadanie=("Ile gramów CaO powstanie z 200 g CaCO₃? Ile dm³ CO₂ (w. n.) wydzieli się przy tym?",
          "n(CaCO₃) = 200 / 100 = 2 mol → n(CaO) = 2 mol → m = 2 · 56 = 112 g; V(CO₂) = 2 · 22,4 = 44,8 dm³"),
 wideo="c9"),
]

# Analogiczny przykład do PD2 — wstawiany na górę strony
PD2 = """<section id="pd2"><h2>Praca domowa 2: jak się do niej zabrać</h2>
<p>Trzy zadania odpowiadają rozdziałom 1–3. Najpierw te rozdziały, potem praca. Poniżej ta sama robota na innych związkach.</p>
<div class="zad"><b>Jak zad. 1</b> · Cu, NaF, HBr, I₂, CH₄, CaO<br>
Cu metal → metaliczne<br>NaF 3,98 − 0,93 = 3,05 → jonowe<br>HBr 2,96 − 2,20 = 0,76 → kowalencyjne spolaryzowane<br>I₂ 0 → kowalencyjne niespolaryzowane<br>CH₄ (C–H) 2,55 − 2,20 = 0,35 → kowalencyjne niespolaryzowane<br>CaO 3,44 − 1,00 = 2,44 → jonowe</div>
<div class="zad"><b>Jak zad. 2</b> · Ca i F, Li i N<br>
Ca grupa 2 → Ca²⁺, F grupa 17 → F⁻, (+2) + 2<br>(−1) = 0 → CaF₂<br>Li grupa 1 → Li⁺, N grupa 15 → N³⁻, 3<br>(+1) + (−3) = 0 → Li₃N</div>
<div class="zad"><b>Jak zad. 3</b> · PCl₃<br>
a) Δχ(P–Cl) = 3,16 − 2,19 = 0,97<br>b) 0,4 ≤ 0,97 ≤ 1,7 → wiązania kowalencyjne spolaryzowane, Pδ⁺–Clδ⁻<br>c) fosfor ma wolną parę → piramida trygonalna, dipole się nie znoszą → cząsteczka polarna (rysunek: <a href="#r3">rozdział 3</a>)</div>
</section>"""
