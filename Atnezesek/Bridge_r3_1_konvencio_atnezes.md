# Bridge szabályzat r3.1 – konvenció-átnézés

> ✅ **Állapot:** feldolgozva az r4.0 verzióban (2026.12.18.). A sorszámok a régi, `4abda37` állapotra vonatkoznak. Csak archívum.

*Átnézett állapot: `README.md` r3.1 (commit `4abda37`). A zárójeles számok a README sorszámai ebben a verzióban.*

**Jelmagyarázat:**
🔴 ellentmondás vagy hiba, ami licit közben félreértéshez vezet ·
🟠 hiány (nincs rá szabály) ·
🟡 eltérés a szokásos (SAYC / 2/1) gyakorlattól – lehet tudatos döntés, de akkor rögzíteni kell ·
⚪ formai / karbantartási

---

## 0. A 12 legfontosabb észrevétel

1. 🔴 **Kickback vs. a saját példák.** A szabály szerint kőr adunál a **4♠** az ászkérdés (1003), a példákban viszont kőr adunál **4NT** a kérdés, a 4♠ pedig cuebid (473–474, 719, 756, 2066). A cuebid-gyorsmenü (2023) a 4♦-t és 4♥-t is cuebidnek veszi, pedig treff/káró adunál ezek a Kickback-kérdések.
2. 🔴 **1M–3M jelentése.** A Bergen szerint 0–5 HCP preempt (410, 484, 1952), a cuebid- és az Exclusion-példában viszont „limit emelés, 10–12” (1022, 1081).
3. 🔴 **2/1 GF.** Az áttekintő tábla szerint a 2-es szintű új szín 10–16 pont (407), a 2/1 fejezet szerint 13+ GF (974). Az 1♠–2♥ példaként GF (973), négy sorral lejjebb „kivétel, mert reverse” (977) – az indoklás hibás: a kőr **alacsonyabb** rangú a pikknél, és válaszoló licitje amúgy sem lehet reverse.
4. 🔴 **A Crawling Stayman félre van írva**, és ütközik a Garbage Stayman-nel (2.8).
5. 🔴 **1NT-re 2-es közbeszólás után a kontra** az egyik helyen Stayman (764–785, 2009), a Lebensohl-táblában büntető/kooperatív (813). A Lebensohl-folytatások egy része kétféle jelentést kap (2.4).
6. 🔴 **Jordan 2NT:** „10+, limit+”, de mindenhol „GF” (515, 568, 587, 1279). Egy 10–12-es limit kéz nem lehet GF. Az 1M–(X) utáni válaszok három helyen háromféleképpen szerepelnek (1NT, 2-es szintű új szín, splinter – 2.6).
7. 🔴 **Két ellentétes kompetitív emelési séma:** overcall után sima emelés = 10–12, ugró = 6–9 (552–553, a kép is ezt mutatja), kontra után sima emelés = 6–9, ugró = 0–6 (512–513).
8. 🔴 **Transzferek 8+ HCP-hez kötve** (610–612), miközben a passz-sor a gyenge 5-ös nemest a Jacobyhoz irányítja (608). Gyenge kézzel így nem lehet kimenekülni 1NT-ből.
9. 🔴 **Szan-tartományok:** 2♣→2NT 22–23 (335, 1935) vs. 22–24 (895, 927, 961); 3NT nyitás 24–26 (336, 1934) vs. 2♣→…→3NT 25–27 (931, 952, 961). 🟠 1NT-re 14–15 HCP-vel nincs licit (3NT 10–13, 4NT 16–17).
10. 🔴 **Gyenge 2-es 11 HCP-vel matematikailag kizárt** a saját szabály szerint: 11 HCP + 6 lap mellett a második leghosszabb szín legalább 3 lapos, így 11+6+3 ≥ 20, vagyis a Rule of 20 miatt 1-es nyitás (337 vs. 344). 🟠 Azonos sebezhetőségre nincs tartomány.
11. 🟠 **Nincs licit a 3 lapos limit emelésre** (10–12 HCP, 3 adu nemes nyitásra). A Bergen 4 lapot, a Jacoby 13+ pontot és 4 lapot kér. A 2. anti-pattern (2121–2123) épp ezt a kezet hozza, és olyan megoldást ajánl (Jacoby / Bergen 3♦), amelyik egyik feltételének sem felel meg.
12. 🟠 **Inverted minor: 7–9 HCP-vel alsó fittel nincs licit** (erős emelés 10+, gyenge 0–6; 421–422).

---

## 1. Eltérések a szokásos gyakorlattól

Ezek nem feltétlenül hibák, de a partnernek (és ellenfélnek alertálva) tudnia kell róluk.

| Téma | A szabályzat | Szokásos | Megjegyzés |
| :---- | :---- | :---- | :---- |
| Rendszeralap | „SAYC nyomán” (3) | – | Valójában 2/1 GF-alapú: 2/1, Bergen, semi-forcing 1NT, Kickback, support double, Puppet, Smolen, upside-down jelzések. Pontosabb cím: „2/1 GF, SAYC-alapokon”. |
| Ászkérdés | Kickback minden színben, alsókban is (999) | SAYC: 4NT Blackwood. 2/1-ben: 4NT RKC 1430, alsókban esetleg Minorwood/Kickback | Sok ütközést okoz (2.1); a TODO szerint a döntés még nyitott (2196), a szöveg szerint már eldőlt. |
| Ászkérdés-válasz közbeszólásnál | DEPO, ászokra (1063–1066) | DOPI/ROPI vagy DEPO, **kulcslapokra** (1430-nál) | Ld. 2.16. |
| Gyenge 2-es | pontosan 6 lap; kedvezőtlen 6–10, kedvező 5–11 (337) | 5–11 körül, jó 6 lapos szín | A 11 HCP felső határ a saját Rule of 20-szal ütközik. |
| Gyenge 3-as | 6–11 pont, 2 figura, pontosan 7 lap (338) | jellemzően 5–10 | 11 HCP + 7 lap + legalább 2 lapos második szín = 20, vagyis a Rule of 20 szerint 1-es nyitás. |
| 3NT nyitás | 24–26 balanced (336) | SAYC: 25–27 | Ütközik a saját 2♣-ággal is. |
| Stayman 1NT után | csak 8–9 HCP; 10+ esetén Puppet 3♣ (609, 614) | Stayman 8+, invitálóval és GF-fel is; Puppet főleg 2NT után | A Smolen viszont GF Staymant feltételez (634). |
| Jacoby- és alsó transzfer | 8+ HCP (610–612) | bármilyen erő (a transzfer a gyenge kéz menekülése is) | Ld. 2.5. |
| 2♣ válaszok | 2♦ = 4–7, 2♥ = 0–3 azonnali dupla negatív (911–912) | SAYC: 2♦ várakozó, minden gyenge kézzel | Létező variáns, de így a kőr pozitív válasz 3♥, ami licitteret eszik. |
| Jordan 2NT | „az eredeti SAYC 2NT-t átfordítjuk” (561) | A SAYC-ben a kontra utáni 2NT tudomásom szerint eleve Jordan (limit raise vagy erősebb) | A választás standard, az indoklás pontatlan. |
| Kompetitív emelés (Mixed Raise) | sima emelés 10–12, ugró 6–9, cuebid 13+ (552–555) | sima emelés 6–9 (3 adu), cuebid limit+, ugró emelés preemptív; „mixed raise” általában az ugró cuebid (4 adu, 6–9) | A kép (`mixed_raise_responses_range.png`) is így mutatja, tehát tudatos, de a kontra utáni sémával fordított (2.7). |
| 1NT–(2X)–X | Stayman (764) | Lebensohl mellett jellemzően büntető vagy értékmutató; a Stayman a cuebid | A dokumentumon belül is ellentmondásos (2.4). |
| Lebensohl a **saját** gyenge 2-esünk kontrája után | 2NT relé (1322–1351) | szokatlan | Itt a 2NT általában Ogust/feature vagy alsó-menekülés. |
| Support double | csak nemes nyitás után (1209) | bármilyen 1-es szintű nyitás után, ha az ellenfél legfeljebb a partner színének 2-es szintjéig szól közbe | A saját példája 1♣ nyitás (1214). |
| Splinter 1M–(X) után | egyszeres ugrás, pl. 1♥–(X)–2♠ (573) | dupla ugrás | A dokumentumon belül is ellentmondásos (2.6). |
| Semi-forcing 1NT | 6–12, 2/1 mellett (394) | 2/1-ben a forcing 1NT a gyakoribb | Legitim választás; a TODO szerint nincs lezárva (2195). |
| Licitszintek | nemes/szan gém 24+, alsó gém 26+ (292–294) | 25–26, illetve 28–29 | Optimistább a szokásosnál – tudatos? |
| Sebezhetőség | osztó szerint, 4 leosztásos ciklus (1458–1465) | Ez a Chicago-szabály; versenyen/BBO-n a táblaszám szerinti 16-os ciklus érvényes | Jelezni kell, melyik játékformára vonatkozik. |
| 1-es szintű új szín válasz | 6–16, felső korláttal (406) | korlátlan (6+, forcing) | A 17+ jump shift miatt következetes, de régies. |
| „Rule of 44” | 4 biztos ütés + LTC ≤ 4 (358–365) | ilyen nevű bevett szabályt nem ismerek | Érdemes forrást adni, vagy saját szabályként jelölni. |

---

## 2. Ellentmondások részletesen

### 2.1 Kickback és a 4-es szintű licitek

- 🔴 A szabály (1001–1005): ♠ adunál 4NT, ♥ adunál **4♠**, ♦ adunál 4♥, ♣ adunál 4♦ az ászkérdés.
  - A Jacoby 2NT példában kőr adunál 4♠ = „ász vagy színhiány pikkből”, majd 4NT = Kickback (473–474).
  - A Puppet folytatásban 4NT = Kickback (719), kőr adunál ez is rossz.
  - A transzfer-folytatásban 4NT = Kickback „a transzferelt nemes az adu” (756), kőr transzfernél ez is rossz. **Ugyanebben a táblában** a 4NT egyúttal „kvantitatív választás” is (753).
  - A Splinter + Kickback példában a 4♠ cuebid, a 4NT kérdés kőr adunál (2066).
  - A cuebid-gyorsmenü (2023) szerint a cuebid 4♣/4♦/4♥, de ♦ adunál a 4♥, ♣ adunál a 4♦ az ászkérdés.
- 🔴 „Ha még nem egyeztünk meg, akkor a 4-es szintű ugrás megegyezés ÉS ászkérdés egyben” (1006) – ez ütközik a splinterrel (1♠–4♦ = splinter, 1446) és az Exclusionnel (a nem hivatkozott `exclusion_RKCB.png` szerint a 4-es szintű ugrás is Exclusion lehet).
- 🟠 Kőr adunál, ha a 4♠ a kérdés, hogyan mutatunk pikk-kontrollt? A pikk-kontroll csak 4NT fölött mutatható, erről nincs szabály.

### 2.2 1M–3M

- 🔴 Bergen: 1M–3M = 0–5 HCP, 4 adu, preempt (410, 484, 1952).
- 🔴 A cuebid-példában 1♠–3♠ = „limit raise, 10–12, 4 lapos fit” (1081), az Exclusion-példában „limit emelés” (1022). A Bergen szerint a limit emelés az 1M–3♦.

### 2.3 2/1 Game Forcing

- 🔴 A 2-es szintű új szín az áttekintő táblában 10–16 pont (407), a 2/1 fejezetben 13+ GF (974).
- 🔴 Az 1♠–2♥ példaként GF (973), majd „NEM 2/1 GF, mert a 2♥ magasabb rangú (reverse)” (977), a Gyorskeresőben pedig GF (1957). Az indoklás hibás: a kőr alacsonyabb rangú a pikknél, ez szabványos 2/1.
- 🟠 Nincs leírva, hogy passzolt kézzel a 2/1 nem GF (a Drury erre épít, de ez nincs kimondva), és hogy mi a nyitó második licitjének jelentése 2/1 után (a példában a 2NT „12–14”, holott a nyitónak 16 HCP-je van – 2098).

### 2.4 1NT-re közbeszólás: kontra és Lebensohl

- 🔴 1NT–(2♦/2♥/2♠)–X: „Stayman-kontra” (764–785, 2009) vs. „penalty/cooperative” (813).
- 🔴 2NT–3♣–3♦: gyenge kézzel lezáró (795), de „3♣/3♦ Lebensohl után = invitálás, 8–9” (816).
- 🔴 2NT–3♣–3♠: invitáló (796), a példában „sign-off, gyenge” (2076). Ráadásul 2♥ közbeszólás után a gyenge pikk-kezet egyszerűen 2♠-vel le lehet zárni (812).
- 🔴 A memóriasegítő ábra (826–839) a „2NT → 3NT, VAN stopper” ágat a 8–9 pontos oszlopba teszi, a tábla szerint ez 10+ GF (821).
- 🔴 A 3-as cuebid 1NT után stopperkérés (799, 817), a gyenge 2-es elleni Lebensohlnál „Stayman-jellegű” (881). A szokásos Lebensohlban a cuebid Stayman.
- 🟠 Ha a kontra büntető és a cuebid stopperkérés, akkor közbeszólás után nincs eszköz a 4-4 nemes fit megtalálására.
- 🔴 A példában a direkt 3♠ „kőr stopper megvan” jelentést kap (2089), a tábla szerint viszont a direkt 3♠ csak 5+ pikket és GF-et jelent, stopperről nem szól (819).

### 2.5 1NT válaszok és transzferek

- 🔴 Passz: „0–7, nincs 5-ös nemes (→ Jacoby) vagy 6-os alsó (→ 2♠)” (608), de a Jacoby és az alsó transzfer 8+ pontot kér (610–612). A Gyorskereső szerint a 2♠ transzfer „gyenge” (1980), és a Jacobyhoz nem kell pont (1978).
- 🔴 Stayman: „8–9 pont” (609), „8+” (623, 1974), a Smolen „10+ GF” Staymannel (634). A Gyorskereső „pontosan 4-4 nemest” ír (1974), a fő tábla „4 kőr ÉS/VAGY 4 pikk”-et (609).
- 🔴 A szuperelfogadás-táblák olyan nyitókezeket feltételeznek, amelyek nem felelnek meg a saját 1NT-definíciónak (4-3-3-3 / 4-4-3-2 / 5-3-3-2, 330):
  - „2♠ = 4 kőr + 5+ pikk” (732),
  - „3♣/3♦ = 4 kőr + 5-ös mellékszín” (734),
  - „4♥ = kevés HCP, sok shape” (736).
- 🔴 A 2NT „szuperelfogadás” pontosan 2 adu mellett (733, 743) nem szuperelfogadás. A max egyszer „17 HCP” (733, 735), máshol „16–17” (758).
- 🔴 A Stayman-példában a 8 HCP-s válaszoló „8+8+8=24”-re hivatkozva gémet mond (2044). A helyes összeg 15–17 + 8 = 23–25, a saját szabály szerint (Stayman 8–9 = invit) ez 3♥ lenne.

### 2.6 Válaszok kontra után (1M–(X)–?) és Jordan 2NT

| Licit | 512–518 | 563–574 | 1273–1283 | Gyorskereső 1986–1997 |
| :---- | :---- | :---- | :---- | :---- |
| 1NT | – | 7–10, NF | **0–8**, NF | 7–10 |
| 2-es szintű új szín | 10+, F1 | 10+, F | **0–8, NF** | – |
| 2NT (Jordan) | 10+, „GF-irány” | 10+, „GF irány”; példa: „GF üzemmód” (587) | 10+, **GF** | 10+ |
| Splinter | – | **2♠** (egyszeres ugrás), 10–13 | **3♠ / 4♣ / 4♦**, 10–13, GF | dupla ugrás |

- 🔴 Ha a Jordan 10+ „limit+”, akkor nem lehet GF – a 10–12 pontos kéz invitáló.
- 🔴 Ha a splinter 10–13, akkor GF-nek sem lehet minden esetben tekinteni. A splinter alsó határa a dokumentumban 10 (573), 12 (1444) és 13 (1955).
- 🔴 „Eredeti SAYC-ben a 2NT itt 13+ balanced” (561) – pontatlan, ld. 1. fejezet.
- 🔴 A cuebid sora „(2♣?? vagy közvetlen 3♣ stb.)” (1283) – lezáratlan, kérdőjeles sor maradt.

### 2.7 Kompetitív emelések: Mixed Raise vs. kontra utáni séma vs. Bergen

- 🔴 Overcall után (1♥–(2♣)–?): 2♥ = 10–12, 3♥ = 6–9 preempt, 4♥ = 0–5 (552–554).
- 🔴 Kontra után (1♥–(X)–?): 2♥ = 6–9 konstruktív, 3♥ = 0–6 preempt, 4♥ = 0–7 (512–514).
  A két séma logikája fordított; a partnernek két külön szabályt kell megjegyeznie hasonló helyzetekre. Ha ez tudatos, külön ki kell emelni.
- 🔴 A Mixed Raise dobozban a Bergen „3♣ = 7–9, 3♦ = 10–11” (541), a Bergen táblában „6–9” és „10–12” (482–483).
- 🟠 Overcall után 6–9 HCP-vel és 3 adu mellett nincs licit (a sima emelés 10–12, a 3♥ preempt, adu-hossz nélkül).

### 2.8 Crawling Stayman

- 🔴 A valódi Crawling Stayman éppen az **1NT–2♣–2♦–2♥** sorozat: gyenge kéz, legalább 4-4 a nemesekben, a nyitó passzol vagy 2♠-re javít a jobb pikk-tartással. A dokumentum ezt „klasszikus Garbage logika, kúszás nélkül”-nek nevezi (659), és a „crawling” nevet az 1NT–2♣–2♥–2♠ sorozatra adja (661).
- 🔴 A 659. sor szerint 2♦ után a nyitó „passz 4 kőrrel, 2♠ 4 pikkel”, csakhogy a 2♦ éppen tagadta a 4 lapos nemest.
- 🔴 A Garbage Stayman szekció szerint 2♦ után a 2♥/2♠ sign-off, a nyitó köteles passzolni (630, 645). A Crawling tábla szerint ugyanez a licit javítást kér (659–660).
- 🔴 „1NT–2♣–2♦–2♠ = 4 pikk + 5+ kőr, gyenge” (660) – 5 kőrrel gyengén transzfer jár (bár a transzfer a dokumentumban 8+, ld. 2.5).
- 🔴 A példa (681–687): a nyitó 2♥-t mond (4 kőr), a válaszolónak is 4 kőre van, tehát megvan a 4-4 kőr fit, mégis 2♠-t mond, és a pikk fitben áll meg. A helyes licit a passz 2♥-n.
- ⚪ A commit-üzenet TODO-ja („check crawling stayman … also vs transfers”) tehát még nyitott.

### 2.9 Jacoby 2NT – a nyitó válaszai

- 🔴 4-es szintű új szín: „4 vagy több lap” (453) vs. „4♣/4♦: 5+ lap” (457).
- 🔴 Pontsávok: 3M = 17–20, 3NT = 13–16, 4M = sign-off (454–458), a „prioritás” lista szerint viszont 4M = 12–14 és 3M = 16+ (464–465). A 12–14 és a 13–16 átfedi egymást, a 16 két helyre esik.
- 🔴 Exclusion-példa (1023): a nyitó 3♦-vel rövidséget mutat, majd 5♣ Exclusionnel treff void-ot, és „a 3♦ csak puhatolózás volt”. A Jacoby-válasz rövidséget ígér, nem „puhatolózás”.

### 2.10 Szan-tartományok és erős 2♣

- 🔴 2♣ → 2NT: 22–23 (335, 1935) vs. 22–24 (895, 927, 948, 961).
- 🔴 3NT: nyitásként 24–26 (336, 1934), 2♣ után 25–27 (931, 952, 961). A 24 csak az egyik, a 27 csak a másik sávban van.
- 🔴 Rule of 44: „ha nincs 21 pont” és „javasolt minimum 18 HCP” (360, 365) vs. az r3.1-es küszöb: 22+ balanced vagy 19+ és 9 ütés.
- 🔴 A 2♣-példa szerint „18 HCP, ~9 ütés, EZ 2♣” (905), a szabály szerint 19+ kell. (A kéz valójában 19 HCP, tehát csak a szám rossz.)
- 🔴 „17 HCP, 6-os pikk → 1♠ + reverse rebid” (904): pikk nyitás után nincs reverse, mert minden más szín alacsonyabb rangú.
- 🔴 A 2♣–2♦ (4–7 pont) után a nyitó 2♥/2♠ licitje csak F1 (925–926), a gyengébb 2♣–2♥ (0–3) után viszont a 2♠ GF (947). Ez fordított logika.
- 🔴 A „2♣–2♦–2NT NF” (927), ugyanakkor „a 22–24 gémszintet kényszerít, ha a válaszolónak 4+ HCP-je van” (935) – és a 2♦ épp 4–7 pontot ígér.
- 🟠 „Puppet (?)” (935) – nyitott kérdés maradt a szövegben.
- 🟠 Unbalanced 21–22 HCP, 9 ütés alatt: az 1-es nyitás felső határa 20 (328–329), a 2♣ 19+ és 9 ütést kér – a kettő között nincs szabály.

### 2.11 Gyenge 2-es és 3-as

- 🔴 A 11 HCP felső határ (337, 1941) a Rule of 20 miatt sosem teljesülhet (ld. 0/10. pont); ugyanez igaz a gyenge 3-as 11 HCP-s felső határára (338).
- 🟠 Azonos sebezhetőségre (mindkét fél mans vagy bell) nincs pontsáv.
- 🔴 A válaszoknál „6–10 pont” (845), máshol 5–11.
- 🔴 Az új szín 10–15, az Ogust 15+ (853–854), átfedés a 15-nél. A `weak2_responses_range.png` szerint: emelés 6–14, új szín 10–14, Ogust 15+; a szövegben az emelés 6–13.
- ⚪ Az Ogust nem „királykérdés” (854), hanem a kéz- és színminőséget kérdezi.

### 2.12 Nyitó viszontválaszai, reverse

- 🔴 1NT rebid: 11–14 (331) vs. 12–14 (377).
- 🔴 2NT rebid: 18–19 balanced, ugrás (332) vs. „stopperkérés vagy slem-tapogatózás” (378).
- 🔴 Reverse: „16–17 HCP-vel gyakran jobb 1NT-vel rebid-elni (11–14)” (988) vs. „17+ kötelező reverse” (988, 2153). 17-nél mindkettő igaz, és 16–17-tel 1NT-t mondani 11–14-es sávban félrevezető.
- 🔴 A viszontválasz-táblában az első szín ismétlése 12–16 (372), a partner színének emelése 13–16 (374), az új szín 13–20 (371), miközben a nyitás minimuma 12.
- 🔴 „Indulóként 16 alatt ne emelj második szintre” (306), a reverse 17+ – a 16 sehova sem tartozik.

### 2.13 Support double és második körös kontrák

- 🔴 Feltétel: „te nyitottál nemest” (1209), a példa 1♣ (1214, 1218). A második feltétel (1210) önellentmondó mondat.
- 🔴 A „nincs 3+ kőr” sorban „X penalty” (1227), pedig ebben a helyzetben az X épp a support double.
- 🔴 1♥–P–1♠–(2♥)–?: X = penalty, 2♠ = 3 lapos fit, 3♠ = 4 lapos (1298–1306). Support double szerint az X = pontosan 3 lap, az emelés = 4 lap.
- 🟠 Support double 18–20 HCP-s nyitóval: a tábla max. 17-ig megy (1222–1224).

### 2.14 Overcall, takeout double, Michaels, Unusual vs Unusual

- 🔴 1-es szintű overcall: 8–17 HCP (1104, 1124), az `overcall.png` szerint 8–10.
- 🔴 Takeout double válasz: „Passz: 0–6 pont, büntető szándék” (1132). Gyenge kézzel nem szabad passzolni (a válasz kötelező, 1130); a büntető passzhoz hosszú, erős adu kell. Az `overcall.png` ezt helyesen mutatja (0–9: új szín ugrás nélkül).
- 🟠 A takeout double-ra adott NT-válaszok (1NT 7–9, 2NT 10–12, 3NT 13–15) csak a képen vannak, a szövegben nincsenek.
- 🔴 „Ugró 2NT direkt nyitás után (passz után): természetes 19–20” (1143) vs. „2NT overcall = Unusual” (1142); a Power double 1NT-je 19–21 (1154).
- 🔴 Power double: a szekció szerint a második licit szín/NT/emelés (1153–1156), a Gyorskereső szerint „kontra második körben” (2008). Az új szín 16–18 átfed az overcall 8–17-es sávjával.
- 🔴 4-es szintű takeout kontra: „0–2 lap a kontrázott színben” vs. „ideális 4-3-3-3” (1169–1170). A (4♠)–X egyszer a takeout-helyzetek között (1164), egyszer büntetőként (1162, 1181, 1186) szerepel.
- 🔴 Michaels: 10+ pont (1355) vs. a táblában 16+ (1110).
- 🔴 Az Unusual 2NT elleni cuebidek: „alsó = limit emelés, felső = GF emelés a mi nemesünkben” (1364–1365) vs. „alsó cue = GF, nincs stopper; felső = GF, van stopper” (1255–1256).
- 🟠 Unusual 2NT ellen nincs licit a negyedik színre (pl. 1♠–(2NT) után a kőr). A korábbi javaslatban („3♥ = természetes”, javaslatfájl 3.3) szerepelt, a README-ből kimaradt.
- 🔴 Cappelletti 2♥ = kőr + alsó, a kontra „penalty kőrre … náluk valószínűleg shortness” (1246) – a 2♥ közbeszólónak 5 kőre van.
- 🔴 „1♥–(2♥ Michaels)–X = penalty, 4+ kőr” (1248): a mi színünkben adott mesterséges Michaels-cuebidet nem a saját színünk hossza miatt kontrázzuk.
- ⚪ A DONT (1244) nem része a rendszernek (Cappelletti-t játszotok); a „Two-suited Double” cím (1235) valójában „kontra kétszínű konvenciók ellen”.

### 2.15 Rekontrák

- 🔴 SOS XX: „3-as szint felett vagy büntető kontra után = menekülés” (1320) vs. „4♠–(X)–P–(P)–XX = konfidens” (1315).
- ⚪ Félrevezető címek: „A) Azonnali XX – partner takeout double-jét követően” (1269) – valójában az ellenfél kontrázta a mi nyitásunkat; „B) Második körös XX” (1296) – a táblában nincs XX.

### 2.16 Slamkérdés: DEPO, Gerber, egyebek

- 🔴 A DEPO „ászokat” számol (1065–1066), a rendszer 1430 kulcslapot.
- 🟠 Nincs szabály arra, ha a kérdést kontrázzák (ROPI), és arra sem, hogy milyen szinttől DEPO (DOPI vs. DEPO).
- 🔴 „A Gerber gyakorlatilag Kickback szan után” (1051) félrevezető: a Gerber 4 ászt számol (0/4, 1, 2, 3), a Kickback 5 kulcslapot 1430 lépcsőkkel.
- 🔴 Puppet: 3♦ után „3NT = 4-4 nemesem van” (710). Ha a válaszolónak mindkét nemesből 4 lapja van, és a nyitónak az egyikből 4 lapja van (ezt jelzi a 3♦), akkor biztos a 4-4 fit, és a 3NT elveszíti.
- 🟠 Gerber „csak 1NT/2NT nyitásra” (1053): mi a helyzet a 2♣–2♦–2NT és az 1NT overcall után?

### 2.17 Értékelés: LTC és Zar

- 🔴 Zar Points (258–263): „HCP + Kontroll pontok (Ász=6, K=4, Q=2, J=1)” – ez duplán számol. A Zar-féle lapérték **önmagában** A=6, K=4, Q=2, J=1 (ez a 4-3-2-1 plusz a kontrollok A=2, K=1). A leírt képlettel egy ász 10-et érne, és a 26-os nyitási küszöb értelmét veszti.
- 🔴 LTC: „Az A, K, Q minden **hiányzó** kártyára –1 vesztő” (242) – helyesen: minden **meglévő** A, K, Q csökkenti a vesztőt. A táblában a nagy slem „10” (250); a klasszikus képlettel (24 − vesztők) a 13 ütéshez 11 vesztő tartozik.

### 2.18 Pontozás

- 🔴 Insult bonus: „50/100 pont” (1501), „100/200 pont” (1506), a mans/bell oszlopozás mintájára. A bónusz sebezhetőségtől független: kontrázva 50, rekontrázva 100.
- 🟠 Hiányzik a kontrázott/rekontrázott többletütés értéke (100/200, illetve 200/400).
- 🟡 A sebezhetőség osztó szerinti táblája Chicago-szabály (ld. 1. fejezet).

---

## 3. Hiányok

**Válaszok nyitásra (közbeszólás nélkül)**
- 🟠 3 lapos limit emelés (10–12) nemes nyitásra; 13+ 3 lapos fittel (2/1 + támogatás?); 1M–4M (gyenge, 5+ adu).
- 🟠 Inverted minor 7–9 HCP-vel; az 1m–2NT / 1m–3NT válaszok jelentése.
- 🟠 1NT: 14–15 HCP balanced; mit csinál a nyitó 16 ponttal a kvantitatív 4NT-re (619: 15 passz, 17 emel)?
- 🟠 1NT: 3-as szintű válaszok (1NT–3♥/3♠, 3♦).
- 🟠 2NT nyitás: a Stayman/transzfer „érvényben”, de nincs tábla; a Puppet feltétele „2NT-re 4–5 HCP” (691) – mi van 6+ ponttal?
- 🟠 2♣-re 8+ HCP-s, 4-4-4-1 kéz (nincs 5 lapos szín, nem balanced).
- 🟠 1NT nyitás vs. 1-es nemes nyitás 15–17 HCP-vel és 5-3-3-2-vel (330 vs. 1937): melyik a szabály?
- 🟠 Erős jump shift (17+) folytatásai; a nyitó 2/1 utáni viszontválaszai (2NT jelentése, „fast arrival” stb.).

**Kompetitív licit**
- 🟠 Negatív kontra: szinthatár (meddig negatív: 2♠? 3♠?), pontigény magasabb szinten, 1♥–(1♠)–X jelentése (nincs „másik nemes”), a nyitó folytatásai, a közbeszólás utáni új szín („free bid”) forcing-e.
- 🟠 Overcall után a partner (advancer) válaszai csak a képen vannak: új szín forcing-e, cuebid jelentése, NT-sávok.
- 🟠 Ugró overcall: gyenge vagy erős? A szöveg nem dönt („ha gyenge ugrást játszotok”, 1119; „csak speciálisan megállapodva”, 1107).
- 🟠 Saját gyenge 2-esünkre az ellenfél **színnel** szól közbe – nincs leírva.
- 🟠 Saját 1NT-nket kontrázzák (1NT–(X)): menekülési rendszer.
- 🟠 Védekezés ellenfél preemptjei és erős 2♣-ja ellen; kontra-típusok általános szabálya (takeout vs. büntető), responsive és maximal double, kijátszást kérő kontra.
- 🟠 Kiegyenlítő (balancing) 1NT pontsávja.

**Egyéb**
- 🟠 3. és 4. kézbeli nyitás: a Drury „könnyített 10–11 pontos nyitásra” épít (1424), de a nyitási szabályok ezt nem engedik meg (12+ vagy Rule of 20). Rule of 15 (4. kéz) sincs.
- 🟠 Passzolt kézzel: 2/1 nem GF, Bergen érvényes-e, Drury 4 lapos fittel.
- 🟠 Ellenjáték: indulókártya-megállapodások (honor-sorozatból melyik lap, AK-ból A vagy K, 4. legjobb vagy 3./5.), dobásjelzés (első dobás: upside-down attitude? Lavinthal? páros-páratlan?), jelzési prioritások.
- 🟠 Kulcslapok közbeszólás esetén (ROPI), ld. 2.16.

---

## 4. Számolási hibák a példákban

| Sor | Kéz | A dokumentum szerint | Valójában | Következmény |
| :---- | :---- | :---- | :---- | :---- |
| 352 | ♠AQxxx ♥xx ♦KJxx ♣Qx | 11 HCP | **12 HCP** | 12+5+4 = 21; 12 ponttal amúgy is nyitni kell |
| 354 | ♠Axxx ♥Qxx ♦KJxx ♣Qx | 11 HCP, „NEM elég” | **12 HCP** | 12+4+4 = 20: a Rule of 20 szerint **nyitandó**, a 315. sor szerint is |
| 579 | ♠Q4 ♥KJ82 ♦QJ76 ♣K85 | 11 HCP | **12 HCP** | a licit (Jordan) így is helyes |
| 903 | ♠AKQ54 ♥AQ32 ♦KQ ♣84 | 20, balanced | 20, de **5-4-2-2** | a saját 1NT-definíció szerint nem balanced |
| 905 | ♠AKQ7654 ♥AKJ ♦7 ♣Q5 | 18 HCP | **19 HCP** | így megfelel a 19+ szabálynak |
| 1117 | ♠KQ954 ♥73 ♦KQT2 ♣94 | 11 HCP | **10 HCP** | – |
| 1118 | ♠AQ7 ♥KJ7 ♦KJ87 ♣Q97 | 15 HCP | **16 HCP** | a ♣Q97 nem „biztos stopper” (1141) |
| 1119 | ♠KQJT98 ♥7 ♦Q3 ♣K842 | 9 HCP | **11 HCP** | **kívül esik** a gyenge ugró overcall 6–10-es sávján |
| 2063 | ♥KQxx ♠Axx ♦Axxx ♣x | – | **12 lap** | hiányzik egy lap; a „4+2=6 kulcslap az 5-ből” (2067) képtelenség – a válaszolónál 3 kulcslap van (♠A, ♦A, ♥K) |
| 2055–2058 | válaszoló „8 HCP” | majd „3♠ (10–12 limit)” | – | a példán belüli ellentmondás |
| 2094–2098 | nyitó ♠AKxxx ♥Kx ♦AQx ♣xxx | 2NT „12–14” | **16 HCP** | a rebid-címke rossz |
| 2133 | splinter-anti-pattern, „11 HCP” | „használj Jacoby 2NT-t” | – | a Jacoby 13+ pontot kér, a splinter 12+ pontot – 11 ponttal egyik sem jár |
| 1419 | LoTT: „nálunk 9 pikk + náluk 8 kőr” | majd „ha 9-9 a fit-eloszlás” | – | a példa számai nem egyeznek |

---

## 5. Lejátszási és ellenjáték-fejezet (röviden)

Ez nem a konvenciók része, de a példák nagy része tanításra jelenleg alkalmatlan:

- **Endplay (1558–1584):** 11 pikk szerepel a diagramban (4+5+1+1). A 2. lépésben benne maradt egy félbehagyott, önmagát javító gondolatmenet („de itt nincs treff a dummyban — pontosabban…”). A 4. lépés („a 2-es lap fölé … a 9 helyett a dámát”) értelmetlen.
- **Safety play, AKxxx–xxx (1862–1867):** 4-1 elosztásnál egyik játékmód sem ad 4 ütést (mindkettővel 3 ütés jön). A kacsázás a belépőproblémára való, nem a 4-1 elleni védelemre. A „mohó játék 4-1-nél 4 ütés” állítás is hibás.
- **Rule of 7 (1879):** a számpélda („5-2 nálunk + 11 az ellenfélnél → 4 körig”) hibás. Helyesen: 7 mínusz a két kéz lapjainak száma a színben, pl. Axx + xx = 5 → 2 hold-up.
- **Loser-on-loser (1819):** a ♣A a dummyban van, a védő mégis ♣A-val indul.
- **Avoidance (1856):** a ♦KQJxx a felvevőnél van, a szöveg mégis „ha a ♦K nyugatnál van”.
- **Dummy reversal (1834–1840):** a hosszú adu a dummyban van, ott vágni éppen nem fordított asztal; a „6+5+1 = 12” számítás nem követhető.
- **Strip squeeze (1771):** a pozícióban nincs káró, a szöveg mégis „♠K-ba kell kárózni”. A lapszámok a négy kézben nem egyeznek. A squeeze- és trump coup-ábrák többségében is eltér a lapok száma kezenként.
- **Ellenjáték:** „Színjáték ellen: színhiányból próbálunk nyitni (amiből 1-2 van)” (1526) – színhiányból (void) nem lehet indulni; rövid színről van szó. Az upside-down attitude leírása („kicsit dobok, majd nagyot”, 1396) echo-t ír le, nem attitude-jelzést.

---

## 6. Formai és karbantartási észrevételek

- ⚪ Fejléc: „Utolsó revízió (r1.8) 2025.09.17.” (7) elavult; az r3.0 és r3.1 dátuma azonos (8–9).
- ⚪ A „Negatív kontra – a Standard SAYC (**B konvenció**)” (529) a régi javaslatfájl (B) opciójára utal, ez a README-ből nem érthető.
- ⚪ A `Bridge_v2_0_javitasi_javaslatok.md` a v2.0-ra vonatkozik, nagy része már be van dolgozva – érdemes archiválni vagy állapotjelzéssel ellátni.
- ⚪ Elavult TODO-k (2196–2198): a Minorwood-kérdés a 999. sor szerint eldőlt, a „2♣–2♦–?” és a „2♣–2♥–?” táblák már nem placeholderek.
- ⚪ Két különböző helyzetet leíró, hasonló című Lebensohl-szekció van gyenge 2-es körül (866–887: az **ellenfél** gyenge 2-esét a partner kontrázza; 1322–1351: a **saját** gyenge 2-esünket kontrázzák). Az első a „Válasz a gyenge 2-esre” (partner nyitott) fejezet alatt van, ami félrevezető.
- ⚪ „Negatív kontra (**overcaller partnereként**)” (1258) – a negatív kontrát a nyitó partnere adja.
- ⚪ Képek:
  - 7 kép nincs sehol hivatkozva (`1430_table`, `OGUST_responses`, `exclusion_RKCB`, `mixed_raise_responses_range`, `strong_minor_raise`, `weak2_responses_range`, `weak_minor_raise`).
  - A káró-ábra alt-szövege „1♣ – 2♣” (433).
  - A beillesztett képek után bent maradtak az „IMAGE PLACEHOLDER” kommentek (429, 434, 1031, 1098).
  - A képek abszolút `blob/main` URL-lel vannak linkelve; relatív út (`Pics/…`) más ágon és forkban is működne.
  - Több kép angol nyelvű weboldal-képernyőkép. A repó nyilvános, ezért érdemes forrást megjelölni, vagy saját táblázatra cserélni.
- ⚪ Elírások: „Karták” (1249), „alaeresztsd” (1898), „tisztaza” (1871), „finiseljük” (1848), „utánna” (1815).
- ⚪ A commit-üzenet TODO-jainak állapota:
  - crawling Stayman: hibás (2.8);
  - mixed vs. Bergen: ellentmondásos (2.7);
  - „a kontra is közbeszólás”: bekerült (493–526);
  - rekontra 10+: következetes, de az SOS-szabály ellentmondásos (2.15).

---

## 7. Javasolt döntési lista a szerzőknek

1. Kickback marad? Ha igen: az összes 4NT-s példát javítani, és rögzíteni, hogy mi a cuebid a Kickback-szint alatt/felett. Ha nem: 4NT RKC 1430 mindenhol.
2. 1M–3M: preempt (Bergen) – a cuebid- és Exclusion-példák javítása.
3. 2/1: 13+ GF mindenhol; az áttekintő tábla 10–16-os sora törlendő; az 1♠–2♥ „kivétel” törlendő.
4. A 3 lapos limit emelés és a 7–9 pontos alsó emelés licitje.
5. 1NT-re 2-es közbeszólás után: X = Stayman **vagy** büntető; a cuebid = Stayman **vagy** stopperkérés. Egy változat, mindkét Lebensohl-szekcióban azonosan.
6. Transzferek: pontigény nélkül (javasolt), vagy a passz-sor javítása.
7. Crawling Stayman: a szabványos változat szerint újraírni, és összefésülni a Garbage Stayman-nel.
8. Szan-tartományok: 2♣→2NT és a 3NT-sáv egységesítése (javasolt a SAYC 22–24 / 25–27).
9. Kompetitív emelések: egy közös séma overcall és kontra után, vagy a különbség explicit kiemelése.
10. Gyenge 2-es/3-as felső határ a Rule of 20-hoz igazítva (pl. max. 10), plusz a sáv azonos sebezhetőségnél.
11. Jordan 2NT: „limit+, invitáló vagy erősebb” (nem GF); a splinter pontos formája kontra után.
12. Support double: bármilyen nyitás után; a második körös kontra-tábla (1298–1306) összefésülése vele.
