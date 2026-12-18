# **BRIDGE SZABÁLYOK**

*(2/1 Game Forcing, SAYC-alapokon)*

**Szerzők:** Jánoki Imre és Uhrin Ákos\
**Verzió:** r4.0 (2026.12.18.)\
**Korábbi verziók:** r1.0 (2023.07.03.) · r1.8 (2025.09.17.) · r3.0 és r3.1 (2026.05.12.)

<a id="jatek-kozben"></a>
## ⚡ Játék közben – gyors navigáció

**Alap pontsávok** (HCP):

| 1 szín | 1NT | 2NT | Erős 2♣ | Gyenge 2 / 3 | Overcall | Takeout X | 1NT overcall | Power X |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 12–21 | 15–17 | 20–21 | 22+ bal. / 19+ és 9 ütés | 6–10 (kedvezőben 5–10) | 8–15 (2-es szint: 11–15) | 12–15 | 15–18 | 16+ |

**Hol a válasz?** Keresd meg a helyzetet, és kattints:

| Helyzet | Ugrás ide |
| :---- | :---- |
| **Én nyitok** | [Első licit](#indulóként--első-licit) · [Rule of 20](#the-rule-of-20) · [3. / 4. kéz](#első-licit) · [a második licitem](#az-induló-viszontválasza-miután-a-partner-válaszolt--nem-passzal) · [2/1 után](#nyito-2-1-utan) · [reverse](#reverse-bidding-fordított-licit) |
| **Partner nyitott, az ellenfél csendes** | [1♣ / 1♦](#segítőként--partner-1--1-nyitására-közbeszólás-nélkül) · [1♥ / 1♠](#segítőként--partner-1-szintű-színes-nyitására-közbeszólás-nélkül) · [1NT](#segítőként--partner-1nt-nyitására-közbeszólás-nélkül) · [2NT](#valaszok-2nt-nyitasra) · [erős 2♣](#válaszok-a-2-indulásra-2--) · [gyenge 2-es](#a-válaszok-közbeszólás-nélkül) · [passzolt kézzel: Drury](#drury-konvenció-passzolt-segítő) |
| **Partner nyitott, az ellenfél beszólt** | [kontrával (1M – X)](#segítőként--partner-11-nyitására-ellenfél-x-elt-takeout-double) · [színnel: negatív kontra](#negatív-kontra-a-standard-sayc-b-konvenció) · [színnel: emelés](#kevert-emelés-mixed-raise) · [1NT-re](#az-ellenfél-kettes-szinten-szólt-közbe--kontra) · [1NT-nket kontrázták](#1nt-kontra-utan) · [gyenge 2-esre](#gyenge-2-re-adott-takeout-double-után--lebensohl-relay) · [Michaels / Unusual 2NT ellen](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual) · [Cappelletti ellen](#two-suited-double) |
| **Én nyitottam, az ellenfél beszólt** | [a nyitásomat kontrázták](#rekontra-erős) · [support double](#support-double) |
| **Az ellenfél nyitott, én következem** | [pont-táblázat](#áttekintő-pont-diagram) · [overcall](#szín-bemondása-overcall) · [takeout kontra](#take-out-double) · [1NT overcall](#1nt-és-2nt-overcall) · [Michaels / Unusual 2NT](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual) · [preempt ellen](#vedekezes-preempt-ellen) · [1NT ellen: Cappelletti](#védekezés-1nt-indulás-ellen--cappelletti) · [újranyitás 4. helyen](#újranyitó-kontra-reopening-double) |
| **Az ellenfél nyitott, partner beszólt** | [overcall után](#gyors-advancer) · [takeout kontra után](#take-out-double) · [gyenge 2-esük kontrája után: Lebensohl](#b-válaszok-közbeszólás-esetén--lebensohl-gyenge-2-es-ellen) · [4-es szintű kontra után](#take-out-double-4-es-magasan) · [Power double](#power-double-erős-kontra-16-hcp) |
| **Mit jelent a kontra / rekontra?** | [kontra-táblázat](#ellenfél-közbeszólt--mit-jelent-a-kontrám) · [általános szabály](#kontra-altalanos-szabaly) · [rekontrák](#rekontra-erős) · [kétszínű licit ellen](#two-suited-double) |
| **Slem** | [gyorsmenü](#slamkereső-szekvenciák--gyorsmenü) · [Kickback](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) · [5NT királykérdés](#5nt-specific-king-ask-királykérdés-kickback-után) · [Exclusion](#exclusion-blackwood) · [Gerber](#gerber-szanra-adott-ász--és-királykérdés) · [DEPO / ROPI](#ha-közbeszóltak-az-ászkérdésre--depo) · [cuebid](#cuebid--első--és-másodkörös-kontrollok) · [splinter](#splinter-bids) |
| **Ellenjáték** | [indulókártya](#indulokartya) · [jelzések](#védekezés--jelzések) · [első dobás](#elso-dobas) · [jelzési prioritás](#jelzesi-prioritas) |
| **Pontozás** | [sebezhetőség (Chicago, BBO, Into Bridge)](#sebezhetőség-vulnerability--licitkezdő-szerint) · [ütésenkénti pontok](#ütésenkénti-pontok) · [bónuszok](#bónuszok-teljesítésért-mans--bell) · [bukás](#bukás-ütésenként) · [többletütések](#tobbletutesek) |

---

## Mi változott az r3.1 → r4.0 között?

Az r3.1 teljes konvenció-átnézése alapján ([átnézés](Atnezesek/Bridge_r3_1_konvencio_atnezes.md)) javítottuk az ellentmondásokat, döntöttünk a nyitott kérdésekben, és pótoltuk a hiányokat.

> ✎ **Jelmagyarázat:** a szövegben a <sup>✎</sup> jel azt mutatja, hogy az adott szabály az r4.0-ban lényegében megváltozott vagy új. (A számolási hibák és elírások javítása nincs jelölve.)

**A legfontosabb szabályváltozások:**

- **1NT-re közbeszólás:** 2♣ után a kontra Stayman; **2♦ / 2♥ / 2♠ után a kontra büntető**, és a Stayman a cuebid (szabványos Lebensohl). → [Kontra 1NT-re közbeszólás után](#az-ellenfél-kettes-szinten-szólt-közbe--kontra), [Lebensohl](#lebensohl-1nt-közbeszólás-ellen)
- **Stayman 8+ ponttal bármilyen erővel** (volt: 8–9); a Puppet 1NT után csak gémerővel, 4-es nemes nélkül. → [Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2), [Puppet](#puppet-stayman-konvenció-1nt--3-vagy-2nt--3)
- **A transzfereknek nincs pontigénye** (volt: 8+), gyenge kézzel ez a menekülés; szuperelfogadás csak a 3M. → [Jacoby transzfer](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre)
- **Crawling Stayman a szabványos változat:** 1NT – 2♣ – 2♦ – 2♥ = gyenge, mindkét nemes; a Garbage Stayman után a nyitó bármelyik válaszát passzoljuk. → [Crawling Stayman](#crawling-creeping-stayman-konvenció)
- **Egységes emelési séma közbeszólás után:** sima emelés 6–9, ugró emelés gyenge, 10+ fittel cuebid (színes közbeszólás után) vagy Jordan 2NT (kontra után). Volt: overcall után 2M = 10–12, 3M = 6–9. → [Emelés színes közbeszólás után](#kevert-emelés-mixed-raise)
- **1M – (X) után** 10+ ponttal mindig XX, Jordan 2NT vagy splinter; az új szín 6–9, NF (volt: 10+, F); az ugró új szín gyenge (volt: splinter); a **Jordan 2NT nem GF**. → [Az ellenfél kontrázott](#ellenfél-kontrázott--ez-is-közbeszólás)
- **Szan-sávok:** 2♣ után 2NT = 22–24 (volt: 22–23), a 3NT nyitás 25–27 (volt: 24–26). → [Induló licitek](#induló-licitek--részletes-táblázat)
- **Erős 2♣ folytatása:** 2♦ (4–7) után a nyitó színes viszontválasza GF, 2♥ (0–3) után csak egy körig forcing. → [Erős 2♣](#erős-2-treff-indulás)
- **Gyenge 2-es és 3-as legfeljebb 10 HCP** (volt: 11); ha a Rule of 20 teljesül, 1-es nyitás. → [Induló licitek](#induló-licitek--részletes-táblázat)
- **Overcall 8–15 HCP** (volt: 8–17), 16+ ponttal Power double; a Michaels 10+ (a táblában volt: 16+). → [Overcall](#szín-bemondása-overcall)
- **Takeout kontrára gyengeség miatt nem passzolunk** (volt: „passz 0–6”); büntető passz csak hosszú, erős aduval. → [Take-out Double](#take-out-double)
- **Unusual 2NT ellen** a felső cuebid limit+ kéz a negyedik színnel (volt: GF emelés a mi nemesünkben). → [Unusual vs Unusual](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual)
- **Jacoby 2NT** után a nyitó 4M = 12–14, 3NT = 15–16, 3M = 17+; a **splinter** mindenhol 12–15 HCP. → [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra), [Splinter](#splinter-bids)
- **Kickback** csak megegyezett adu után; a Kickback-szín kontrollja a 4NT; a „4-es szintű ugrás = ászkérdés” szabály törölve. A **DEPO kulcslapokat** számol, kontrára **ROPI**. A void-válaszok is a Kickback-kérdéstől számolt lépcsőkben ([Void válaszok](#void-válaszok-1430-ban)). → [Kickback](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430), [DEPO](#ha-közbeszóltak-az-ászkérdésre--depo)
- **Support double** bármilyen 1-es nyitás után, pontosan 3 lap bármilyen erővel. → [Support Double](#support-double)
- **A saját gyenge 2-esünk kontrája után** ugyanaz a rendszer, mint közbeszólás nélkül (a 2NT Lebensohl-relé helyett Ogust). → [Ha a gyenge 2-esünkre közbeszólnak](#gyenge-2-re-adott-takeout-double-után--lebensohl-relay)
- **A nyitó második licitje:** 1NT = 12–14, ugró 2NT = 18–19 (volt: stopperkérés); 12–16 ponttal nincs reverse; 2/1 mindenhol 13+ GF, az 1♠ – 2♥ is (5+ kőr). → [Viszontválasz](#az-induló-viszontválasza-miután-a-partner-válaszolt--nem-passzal), [2/1](#21-game-forcing-kettő-az-egyre-game-force)
- **Licitszintek:** nemes gém és 3NT 25+, alsó gém 28+ (volt: 24+ / 26+); a Rule of 44 helyett határeset a 2♣-nál. → [Licitszintek](#licitálási-szintek-a-partnerség-két-kezében-összesen)
- **Értékelés és pontozás:** az LTC-számolás és a Zar-képlet javítva (nagy slem: 11 vesztő); az insult bonus sebezhetőségtől független (50 / 100). → [LTC és Zar](#lapérték-finomítás--ltc-és-zar-points), [Kontra hatása](#kontra-hatása)

**Új részek:**

- [Válaszok a partner overcalljára (advancer)](#advancer) és [overcall pont-táblázat](#áttekintő-pont-diagram) (az ábra helyett)
- Ellenjáték: [indulókártya](#indulokartya), [első dobás](#elso-dobas), [jelzési prioritás](#jelzesi-prioritas)
- [Válaszok 2NT nyitásra](#valaszok-2nt-nyitasra); [a nyitó második licitje 2/1 után, fast arrival](#nyito-2-1-utan)
- Válaszok: 3 lapos limit emelés, 1M – 4M ([áttekintő tábla](#áttekintő-táblázat)); 1m – 1NT / 2NT / 3NT ([inverted minor](#inverted-minor-csak-nem-nemes-nyitásra)); 1NT – 3♦ / 3♥ / 3♠ ([1NT válaszok](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül))
- Nyitás: felső határ 21, 3. kéz, 4. kéz (Rule of 15) → [Első licit](#első-licit); passzolt kéz → [Drury](#drury-konvenció-passzolt-segítő)
- Versenylicit: [negatív kontra 3♠-ig, free bid](#negatív-kontra-a-standard-sayc-b-konvenció); [ha az 1NT-nket kontrázzák](#1nt-kontra-utan); [védekezés preempt és erős 2♣ ellen](#vedekezes-preempt-ellen); [mikor takeout és mikor büntető a kontra (responsive, indulásjelző)](#kontra-altalanos-szabaly)
- [Sebezhetőség BBO-hoz és Into Bridge-hez (táblaszám szerint)](#sebezhetőség-vulnerability--licitkezdő-szerint); [többletütések](#tobbletutesek)

**Lejátszási taktikák:** a hibás példák javítva vagy újraírva — [endplay](#példa-endplay-elimináció-és-beadás), [simple](#példa-pozicionális-squeeze), [double](#double-squeeze) és [strip squeeze](#strip-squeeze), [Vienna coup](#vienna-coup), [trump coup](#trump-coup), [loser-on-loser](#loser-on-loser-play), [dummy reversal](#dummy-reversal), [avoidance](#avoidance-play), [safety play](#safety-play), [Rule of 7](#hold-up-play-várakozás). A végállásokat double-dummy számítással ellenőriztük; a criss-cross, a trump és a guard squeeze ábra nélkül, szövegesen szerepel.

<details>
<summary><b>Korábbi változások (r1.8 → r3.1)</b></summary>

> 💡 **Mi változott a r1.8 → r2.0 között?**
Struktúrális változás a Google Docsban, ami alapjául szolgált a jelen markdownnak.

> 💡 **Mi változott a r2.0 → r2.1 között?**
> - Ellentmondások, inkonzisztenciák fixálva: game prémium, negatív double nemes szín hossza kérdés, 1NT->4NT kvantitatív, Stayman kiegészítés (Garbage Stayman, Smolen), Kickback választva (vs minorwood), gyenge 2-es vs rule of 20
> - Kidolgozott részek: exclusion Blackwood szöveges magyarázat, 5NT királykérdés Kickbackkel, power double részletes ágak, újranyitó kontra leírás, Cappelletti viszontválaszok
> - Új tartalmak: Bergen raises (2/1 rendszer szerves része), Western Cue bid stopper, Unusual vs Unusual védekezés, 1NT semi-forcing, Drury (passzolt segítő), Reverse bidding fejezet (2/1)

> 💡 **Mi változott a r2.1 → r3.0 között?**
> - Konzisztens belső linkek a teljes dokumentumban a könnyebb navigációhoz.
> - Új [**Gyorskereső táblázat**](#gyorskereső-játék-közben) játék közbeni döntéstámogatáshoz.
> - Új nagy fejezet: [**Lejátszási taktikák**](#lejátszási-taktikák) – endplay, squeeze családok (strip squeeze-szel együtt), coup-ok, avoidance, safety play, hold-up, communication, counting – részletes példákkal.
> - Bedolgozva: [LTC és Zar Points](#lapérték-finomítás--ltc-és-zar-points), [Cuebid kontrollok](#cuebid--első--és-másodkörös-kontrollok), [Gyakori licitálási hibák](#gyakori-licitálási-hibák--anti-pattern-szekció), [Példa licitsorozatok](#példa-licitsorozatok-minden-főbb-konvencióhoz).
> - Pótolva a hiányzó pontozási sorok (kontrázott / rekontrázott bukás).
> - A hivatkozott, de korábban üres szekciók kapnak vagy magyarázó szöveget, vagy explicit ábra-placeholdert.

> 💡 **Mi változott a r3.0 → r3.1 között?**
> - **Erős 2♣ feltételek pontosítása:** 22+ HCP balanced **vagy** 19+ HCP + 9+ playing trick (eloszlásos). A korábbi „17 HCP" küszöb javítva minden helyen (induló-táblázat, részletes szekció, Gyorskereső).
> - Új: [Crawling (Creeping) Stayman](#crawling-creeping-stayman-konvenció) — gyenge kézzel 1NT-ből menekülés 4-4 nemes-fittel.
> - Új: [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) — 4+ adu + 10+ HCP take-out double után.
> - Új: [Az ellenfél kontrázott — ez **is** közbeszólás](#ellenfél-kontrázott--ez-is-közbeszólás) — explicit struktúra (direct raise / jump raise / Jordan 2NT / XX) takeout double után.
> - Bergen Raises vs. Mixed Raise distinkció kifejtve a Mixed Raise szekcióban.

</details>

## Tartalomjegyzék

- [**BRIDGE SZABÁLYOK**](#bridge-szabályok)
  - [⚡ Játék közben – gyors navigáció](#jatek-kozben)
  - [Mi változott az r3.1 → r4.0 között?](#mi-változott-az-r31--r40-között)
  - [Tartalomjegyzék](#tartalomjegyzék)
  - [Bridge alapok](#bridge-alapok)
    - [Pontok (HCP – High Card Points)](#pontok-hcp--high-card-points)
    - [Eloszlási (többlet) pontok](#eloszlási-többlet-pontok)
    - [Lapérték-finomítás – LTC és Zar Points](#lapérték-finomítás--ltc-és-zar-points)
      - [**Losing Trick Count (LTC) – Veszítendő ütések száma**](#losing-trick-count-ltc--veszítendő-ütések-száma)
      - [**Zar Points (Zar Petkov rendszere)**](#zar-points-zar-petkov-rendszere)
    - [Színek rangsora](#színek-rangsora)
    - [Nemes szín preferencia (segítőként)](#nemes-szín-preferencia-segítőként)
    - [Licitálási szintek (a partnerség két kezében összesen)](#licitálási-szintek-a-partnerség-két-kezében-összesen)
  - [Az Induló szabályai (az első, aki nem passzol)](#az-induló-szabályai-az-első-aki-nem-passzol)
    - [Első licit](#első-licit)
    - [Általános irányelvek](#általános-irányelvek)
    - [Induló licitek – részletes táblázat](#induló-licitek--részletes-táblázat)
    - [The Rule of 20](#the-rule-of-20)
    - [Az induló viszontválasza (miután a partner válaszolt – nem passzal)](#az-induló-viszontválasza-miután-a-partner-válaszolt--nem-passzal)
  - [A Segítő szabályai (miután az Induló megnyitotta a licitet)](#a-segítő-szabályai-miután-az-induló-megnyitotta-a-licitet)
    - [Semi-forcing 1NT (1M – 1NT)](#semi-forcing-1nt-1m--1nt)
    - [A) Első válasz – ha az ellenfél NEM szólt közbe](#a-első-válasz--ha-az-ellenfél-nem-szólt-közbe)
      - [Áttekintő táblázat](#áttekintő-táblázat)
      - [Inverted minor (csak nem nemes nyitásra)](#inverted-minor-csak-nem-nemes-nyitásra)
      - [Az induló viszontválaszai inverted minor sima emelés után](#az-induló-viszontválaszai-inverted-minor-sima-emelés-után)
      - [Jacoby 2NT (segítőként, csak nemes nyitásra)](#jacoby-2nt-segítőként-csak-nemes-nyitásra)
      - [Bergen Raises](#bergen-raises)
    - [B) Első válasz – ha az ellenfél KÖZBESZÓLT](#b-első-válasz--ha-az-ellenfél-közbeszólt)
      - [Az ellenfél kontrázott — ez **is** közbeszólás](#ellenfél-kontrázott--ez-is-közbeszólás)
      - [Negatív kontra](#negatív-kontra-a-standard-sayc-b-konvenció)
      - [Emelés színes közbeszólás után (cuebid-emelés)](#kevert-emelés-mixed-raise)
      - [Jordan 2NT (4+ fit + 10+ HCP take-out double után)](#jordan-2nt-4-fit--10-hcp-take-out-double-után)
  - [Válaszok az 1NT vagy 2NT indulásra](#válaszok-az-1nt-vagy-2nt-indulásra)
    - [A) Segítő válaszai 1NT indulásra (közbeszólás nélkül)](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül)
      - [Stayman, Smolen és Garbage Stayman konvenciók (1NT → 2♣)](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2)
      - [Crawling (Creeping) Stayman konvenció](#crawling-creeping-stayman-konvenció)
      - [Puppet Stayman konvenció (1NT → 3♣ vagy 2NT → 3♣)](#puppet-stayman-konvenció-1nt--3-vagy-2nt--3)
      - [Jacoby transzfer I. és II. (1NT → 2♦ kőrre, 1NT → 2♥ pikkre)](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre)
    - [B) Válaszok 1NT indulásra, ha az ellenfél közbeszólt](#b-válaszok-1nt-indulásra-ha-az-ellenfél-közbeszólt)
      - [Ha a saját 1NT-nket kontrázzák](#1nt-kontra-utan)
      - [Az ellenfél kettes szinten szólt közbe – kontra](#az-ellenfél-kettes-szinten-szólt-közbe--kontra)
      - [Lebensohl 1NT közbeszólás ellen](#lebensohl-1nt-közbeszólás-ellen)
    - [C) Segítő válaszai 2NT nyitásra (20–21 HCP)](#valaszok-2nt-nyitasra)
  - [Válasz a gyenge 2-esre](#válasz-a-gyenge-2-esre)
    - [A) Válaszok közbeszólás nélkül](#a-válaszok-közbeszólás-nélkül)
      - [OGUST – válaszok az induló kérdésére (2♥ → 2NT → ?)](#ogust--válaszok-az-induló-kérdésére-2--2nt--)
    - [B) Ha a gyenge 2-esünkre közbeszólnak](#b-ha-a-gyenge-2-esünkre-közbeszólnak)
  - [Erős 2 treff indulás](#erős-2-treff-indulás)
    - [Válaszok a 2♣ indulásra (2♣ → ?)](#válaszok-a-2-indulásra-2--)
    - [Az induló viszontválaszai a 2♦ negatív válaszra (2♣ → 2♦ → ?)](#az-induló-viszontválaszai-a-2-negatív-válaszra-2--2--)
    - [Az induló viszontválaszai a 2♥ dupla negatív válaszra (2♣ → 2♥ → ?)](#az-induló-viszontválaszai-a-2-dupla-negatív-válaszra-2--2--)
    - [Egyéb megfontolások az erős 2 treff után](#egyéb-megfontolások-az-erős-2-treff-után)
  - [2/1 Game Forcing és Reverse Bidding](#21-game-forcing-és-reverse-bidding)
    - [2/1 Game Forcing (Kettő az egyre Game Force)](#21-game-forcing-kettő-az-egyre-game-force)
    - [Reverse Bidding (Fordított licit)](#reverse-bidding-fordított-licit)
  - [Slamkereső konvenciók](#slamkereső-konvenciók)
    - [Kickback (helyett 4NT!) – Roman Key Card Blackwood (RKC) ászkérdés – 1430](#kickback-helyett-4nt--roman-key-card-blackwood-rkc-ászkérdés--1430)
    - [Exclusion Blackwood](#exclusion-blackwood)
    - [Void válaszok 1430-ban](#void-válaszok-1430-ban)
    - [5NT Specific King Ask (Királykérdés Kickback után)](#5nt-specific-king-ask-királykérdés-kickback-után)
    - [Adu dáma megkérdezése RKC-ra érkezett válasz után](#adu-dáma-megkérdezése-rkc-ra-érkezett-válasz-után)
    - [Gerber (szanra adott) ász- és királykérdés](#gerber-szanra-adott-ász--és-királykérdés)
    - [Ha közbeszóltak az ászkérdésre – DEPO](#ha-közbeszóltak-az-ászkérdésre--depo)
    - [Cuebid – első- és másodkörös kontrollok](#cuebid--első--és-másodkörös-kontrollok)
  - [Overcallok és kompetitív licitek](#overcallok-és-kompetitív-licitek)
    - [Áttekintő pont-táblázat](#áttekintő-pont-diagram)
    - [Szín bemondása (overcall)](#szín-bemondása-overcall)
    - [Válaszok a partner overcalljára (advancer)](#advancer)
    - [Take-out Double](#take-out-double)
    - [1NT és 2NT overcall](#1nt-és-2nt-overcall)
    - [Power Double (Erős Kontra, 16+ HCP)](#power-double-erős-kontra-16-hcp)
    - [Take-out Double 4-es magasan](#take-out-double-4-es-magasan)
    - [Védekezés az ellenfél preemptje és erős 2♣-ja ellen](#vedekezes-preempt-ellen)
      - [Ha a partner kontrázta a gyenge 2-esüket – Lebensohl](#b-válaszok-közbeszólás-esetén--lebensohl-gyenge-2-es-ellen)
    - [Mikor takeout és mikor büntető a kontra?](#kontra-altalanos-szabaly)
    - [Újranyitó kontra (Reopening Double)](#újranyitó-kontra-reopening-double)
    - [Support Double](#support-double)
    - [Kontra az ellenfél kétszínű licitje ellen](#two-suited-double)
    - [Negatív kontra (a nyitó partnereként)](#negatív-kontra-overcaller-partnereként)
    - [Rekontra (erős)](#rekontra-erős)
    - [Ha a saját gyenge 2-esünkre közbeszólnak](#gyenge-2-re-adott-takeout-double-után--lebensohl-relay)
    - [Michaels cuebid, Unusual 2NT és a védekezés ellenük](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual)
    - [Védekezés 1NT indulás ellen – Cappelletti](#védekezés-1nt-indulás-ellen--cappelletti)
  - [Egyebek – egyéb konvenciók](#egyebek--egyéb-konvenciók)
  - [Ellenjáték (jelzések)](#ellenjáték-jelzések)
    - [Indulókártya](#indulokartya)
    - [Attitude (upside-down)](#attitude-upside-down)
    - [Count (upside-down)](#count-upside-down)
    - [Suit-preference](#suit-preference)
    - [Első dobás (ha nem tudok színt adni)](#elso-dobas)
    - [Jelzési prioritás](#jelzesi-prioritas)
  - [Slem- és game-erő megbeszélése](#slem--és-game-erő-megbeszélése)
    - [The Law of Total Tricks](#the-law-of-total-tricks)
    - [Drury Konvenció (Passzolt segítővel)](#drury-konvenció-passzolt-segítővel)
    - [Western Cue bid (Stopper-kérés)](#western-cue-bid-stopper-kérés)
    - [Splinter bids](#splinter-bids)
    - [Fourth suit forcing (Negyedik szín forcing)](#fourth-suit-forcing-negyedik-szín-forcing)
  - [Pontozás](#pontozás)
    - [Sebezhetőség (vulnerability) – Chicago és táblaszám szerint](#sebezhetőség-vulnerability--licitkezdő-szerint)
    - [Ütésenkénti pontok](#ütésenkénti-pontok)
    - [Bónuszok teljesítésért (mans / bell)](#bónuszok-teljesítésért-mans--bell)
    - [Bukás ütésenként](#bukás-ütésenként)
    - [Kontra hatása](#kontra-hatása)
    - [Rekontra hatása](#rekontra-hatása)
    - [Többletütések](#tobbletutesek)
  - [Játékmenet alapok](#játékmenet-alapok)
    - [Impassz (finesse)](#impassz-finesse)
    - [Hogyan nyitunk](#hogyan-nyitunk)
    - [Osztás és lejátszás](#osztás-és-lejátszás)
- [🎴 Lejátszási taktikák](#-lejátszási-taktikák)
  - [Endplay (kényszerkijátszás)](#endplay-kényszerkijátszás)
    - [Példa endplay (elimináció és beadás)](#példa-endplay-elimináció-és-beadás)
  - [Squeeze – általános alapelvek](#squeeze--általános-alapelvek)
    - [Alapfeltételek (BLUE-CASH-szerű mnemonika)](#alapfeltételek-blue-cash-szerű-mnemonika)
  - [Simple squeeze](#simple-squeeze)
    - [Példa (pozicionális squeeze)](#példa-pozicionális-squeeze)
    - [Pozicionális vs. automatikus squeeze](#pozicionális-vs-automatikus-squeeze)
  - [Vienna coup](#vienna-coup)
    - [Klasszikus Vienna pozíció (csak a kőr szín)](#klasszikus-vienna-pozíció-csak-a-kőr-szín)
  - [Double squeeze](#double-squeeze)
    - [Példa](#példa)
  - [Criss-cross squeeze](#criss-cross-squeeze)
  - [Trump squeeze](#trump-squeeze)
    - [Lényeg](#lényeg)
  - [Strip squeeze](#strip-squeeze)
    - [Lényeg](#lényeg-1)
    - [Példa](#példa-1)
  - [Compound squeeze](#compound-squeeze)
  - [Guard squeeze](#guard-squeeze)
    - [Lényeg](#lényeg-2)
  - [Trump coup](#trump-coup)
    - [Klasszikus példa (adu: pikk, 2 lap van hátra)](#klasszikus-példa-adu-pikk-2-lap-van-hátra)
  - [Coup en passant](#coup-en-passant)
  - [Loser-on-loser play](#loser-on-loser-play)
    - [Példa loser-on-loser](#példa-loser-on-loser)
  - [Dummy reversal](#dummy-reversal)
    - [Példa (csak a lényeges színek)](#példa-csak-a-lényeges-színek)
  - [Avoidance play](#avoidance-play)
    - [Tipikus avoidance helyzet](#tipikus-avoidance-helyzet)
  - [Safety play](#safety-play)
    - [Példa: AKxxx az asztalon, belépő nélkül (4 ütésért)](#példa-akxxx-az-asztalon-belépő-nélkül-4-ütésért)
  - [Hold-up play (várakozás)](#hold-up-play-várakozás)
  - [Communication play (átmenetek)](#communication-play-átmenetek)
    - [Klasszikus unblocking példa](#klasszikus-unblocking-példa)
    - [Entries számolása indulás után](#entries-számolása-indulás-után)
  - [Counting – a felvevő alapdiszciplínája](#counting--a-felvevő-alapdiszciplínája)
    - [Mnemonika a count-hoz: „**LFP-O**"](#mnemonika-a-count-hoz-lfp-o)
- [📋 Gyorskereső (játék közben)](#-gyorskereső-játék-közben)
  - [Indulóként – Első licit](#indulóként--első-licit)
  - [Segítőként – Partner 1-szintű színes nyitására (közbeszólás nélkül)](#segítőként--partner-1-szintű-színes-nyitására-közbeszólás-nélkül)
  - [Segítőként – Partner 1♣ / 1♦ nyitására (közbeszólás nélkül)](#segítőként--partner-1--1-nyitására-közbeszólás-nélkül)
  - [Segítőként – Partner 1NT nyitására (közbeszólás nélkül)](#segítőként--partner-1nt-nyitására-közbeszólás-nélkül)
  - [Segítőként – Partner 1♥/1♠ nyitására, ellenfél X-elt](#segítőként--partner-11-nyitására-ellenfél-x-elt-takeout-double)
  - [Partner overcallozott – mit mondok?](#gyors-advancer)
  - [Ellenfél közbeszólt – mit jelent a kontrám?](#ellenfél-közbeszólt--mit-jelent-a-kontrám)
  - [Slamkereső szekvenciák – gyorsmenü](#slamkereső-szekvenciák--gyorsmenü)
  - [Védekezés – jelzések](#védekezés--jelzések)
  - [Példa licitsorozatok minden főbb konvencióhoz](#példa-licitsorozatok-minden-főbb-konvencióhoz)
    - [Stayman + 4-3 nemes felderítés](#stayman--4-3-nemes-felderítés)
    - [Jacoby transfer + szuper-elfogadás](#jacoby-transfer--szuper-elfogadás)
    - [Negative double + folytatás](#negative-double--folytatás)
    - [Splinter + Kickback slem](#splinter--kickback-slem)
    - [Lebensohl 1NT ellen + különböző folytatások](#lebensohl-1nt-ellen--különböző-folytatások)
    - [2/1 Game Forcing + lassú szerkezet-feltárás](#21-game-forcing--lassú-szerkezet-feltárás)
    - [Bergen mass-emelés példa](#bergen-mass-emelés-példa)
  - [Gyakori licitálási hibák – anti-pattern szekció](#gyakori-licitálási-hibák--anti-pattern-szekció)
    - [1. Stayman 4 lapos major trumf nélkül](#1-stayman-4-lapos-major-trumf-nélkül)
    - [2. Túl erős nemes-emelés gyenge kerettel](#2-túl-erős-nemes-emelés-gyenge-kerettel)
    - [3. Fourth-suit forcing helyett természetes 4. szín](#3-fourth-suit-forcing-helyett-természetes-4-szín)
    - [4. Splinter ász-szingli/színhiány esetén](#4-splinter-ász-szingliszínhiány-esetén)
    - [5. 1NT-re 4NT-vel ászkérdést indítani](#5-1nt-re-4nt-vel-ászkérdést-indítani)
    - [6. Gyenge 2-es Rule of 20-as kézzel](#6-gyenge-2-es-rule-of-20-as-kézzel)
    - [7. Reverse hiányában elveszett 17 HCP](#7-reverse-hiányában-elveszett-17-hcp)
  - [TODO – kidolgozandó és olvasnivalók](#todo--kidolgozandó-és-olvasnivalók)
    - [Alapok és értékelés](#alapok-és-értékelés)
    - [Lebensohl és kapcsolódó konvenciók](#lebensohl-és-kapcsolódó-konvenciók)
    - [Felvevő technikák (declarer play)](#felvevő-technikák-declarer-play)
    - [További olvasnivalók](#további-olvasnivalók)
    - [Cue bidek és slem-keresés](#cue-bidek-és-slem-keresés)
    - [BBO referencia (AdvGIB 2/1)](#bbo-referencia-advgib-21)
    - [Még kidolgozandó témák a következő iterációhoz](#még-kidolgozandó-témák-a-következő-iterációhoz)

---

## Bridge alapok

A bridge négy játékos kártyajátéka, ahol egymással szemben ülő játékosok együttműködnek párokban. Egy színből összesen 13 lap van.

### Pontok (HCP – High Card Points)

A figura pontok (HCP) az alapja a kéz erejének értékelésekor:

| Ász (A) | Király (K) | Dáma (D / Q) | Bubi (J / Jumbó) |
| :---- | :---- | :---- | :---- |
| 4 pont | 3 pont | 2 pont | 1 pont |

A pakli összes figura pontja: **40**.

### Eloszlási (többlet) pontok

- **Színhiány (void):** 3 pont (ha az ellenfél színéből: 5)
- **Egyke lap (singleton):** 2 pont (ha az ellenfél színéből: 3)
- **Doubleton (két lap egy színből):** 1 pont
- **Hosszú adu szín:** 8 lap fölött minden további lapért +1 pont
- **Hosszú nem adu szín:** értékelni kell, jó lehet benne eldobni a kiadókat. Az 5., 6., 7., stb. hosszért egy-egy többletpont, ha van hozzá honor.
- **Védtelen honorok:** −1 pont az önmagában álló K, Q vagy J esetében (pl. singleton király). A „bare honor" duplán számít: nincs hossz mögötte, ráadásul az ellenfél könnyen leveheti.

ℹ️ További olvasnivaló: [Hand evaluation – Wikipedia](https://en.wikipedia.org/wiki/Hand_evaluation)

### Lapérték-finomítás – LTC és Zar Points

A HCP + elosztási pont rendszer mellett két modern, finomabb értékelési módszer is használható (különösen, ha [fit](#nemes-szín-preferencia-segítőként) már megtalálva van):

#### **Losing Trick Count (LTC) – Veszítendő ütések száma**

Színenként megszámoljuk, hány **biztos vesztő ütés** van a kezünkben:

- Hosszúság szerint: max. **3 vesztő** egy 3+ lapos színben, max. **2 vesztő** 2 lapos színben, max. **1 vesztő** szingliben, **0 vesztő** voidban.
- Egy színben annyi vesztő van, ahány **hiányzik** az A, K, Q közül (de legfeljebb a szín hossza): minden **meglévő** A, K, Q *–1 vesztő*. Példa: 3 lapos színben Axx = 2 vesztő (a K és Q hiányzik); AKx = 1 vesztő; AKQ = 0 vesztő; Kx = 1 vesztő; xx = 2 vesztő.<sup>✎</sup>

**Klasszikus LTC szabály (fit megtalálva):**

| Saját + partner LTC összege | Javasolt vállalás |
| :---- | :---- |
| 14 | 4-es szint / game |
| 12 | Kis slem (6-os szint) |
| 11 | Nagy slem (7-es szint)<sup>✎</sup> |

> 💡 Az LTC kiváló kiegészítője a HCP-nek, mert érzékeny az **eloszlásra**. Egy 12 HCP-s, 1-5-4-3-as nyitókéz erősebb (8 vesztő), mint egy 13 HCP-s 4-3-3-3-as (9 vesztő).

#### **Zar Points (Zar Petkov rendszere)**

Egy átfogóbb értékelési mechanizmus, ami egyetlen számba sűríti a HCP-t, az elosztást és a kontrollokat:

```
Zar Pontok = Lapérték (Ász=6, K=4, Q=2, J=1 — ez már a HCP és a kontrollok
                        együtt: 4-3-2-1 + kontroll A=2, K=1; külön HCP-t NEM adunk hozzá!)
           + Két leghosszabb szín hossza (összeadva)
           + (Leghosszabb szín − legrövidebb szín) különbsége
```

**Tipikus küszöbök:**<sup>✎</sup> Az 1-szintű nyitáshoz **26 Zar pont** kell. Game-hez kb. 52, kis slemhez 62, nagy slemhez 67. Erősen segít „határeseti" lapoknál (pl. „11 HCP, 6-3-3-1 — kell-e nyitni?").

### Színek rangsora

```
Nem nemes: ♣ Treff → ♦ Káró
   <
Nemes:     ♥ Kőr  → ♠ Pikk
   <
Szan (NT)
```

### Nemes szín preferencia (segítőként)

- 4 kőr és 4 pikk → **kőrt** mond
- 5 kőr és 5 pikk → **pikket** mond
- 4 kőr és 5 pikk → **pikket** mond (a hosszabbat)
- 5 kőr és 4 pikk → **kőrt** mond (a hosszabbat)

### Licitálási szintek (a partnerség két kezében összesen)

A két kéz együttes pontja és aduszámának függvényében:

| Vállalás | Pontok (összesen) | Egyéb feltétel |
| :---- | :---- | :---- |
| Színjáték (1, 2 vagy 3) | 18–23 pont | min. 8 adu (lehet 7, ha nincs fit) |
| Szan (1NT vagy 2NT) | 20–23 pont | lehetőleg nincs 8 a nemes színekből |
| Nemes gém (4♥, 4♠) | 25+ pont (24 jó lappal)<sup>✎</sup> | min. 8 adu |
| Nem nemes gém (5♣, 5♦) | 28+ pont<sup>✎</sup> | min. 8 adu |
| Szan gém (3NT) | 25+ pont (24 jó lappal)<sup>✎</sup> | lehetőleg nincs 8 egy színből sem |
| Kis slem (6 bármiből) | 32–33+ pont (NT: 33+) | min. 4 az 5 kulcslapból* |
| Nagy slem (7 bármiből) | 35–37+ pont (NT: 37+) | mind 4 ász + adu király + más király/hosszú szín |

*Kulcslapok (key cardok): a 4 ász és az adu király. Lásd: [Kickback RKC 1430](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430).

> 💡 **Mindig értékeld a lapot!** Szokatlan eloszlás, sok adu, erős mellékszín vagy színhiány esetén kevesebb pont is elég lehet. Kombináld a HCP-t [LTC-vel](#lapérték-finomítás--ltc-és-zar-points), amint fit van.

---

## Az Induló szabályai (az első, aki nem passzol)

> 💡 Indulóként 12–16 ponttal ne emeld a licitet a második szintre,<sup>✎</sup> kivéve ha:
> - A partner színét emeled (1♦ → 1♠ → 2♠).
> - A saját extrahosszú (6+) színedet ismétled magasabb szinten.
> - Második, alacsonyabb rangú színt mutatsz be (4+ lappal): 1♦ → 1♠ → 2♣.
>
> Ha az első kéz felülmúlja ezt — pl. 17+ HCP-vel második szinten *magasabb* rangú új színt mondasz be → [reverse bid](#21-game-forcing-és-reverse-bidding)!

### Első licit

Mindig hívj 1-es színt, ha legalább 12 pontod van. Nyithatsz kevesebb pontból is (10–12), ha hosszú színed van vagy kedvező az eloszlás — alkalmazd [a Rule of 20-at](#the-rule-of-20)!

- **Felső határ:** az 1-es színnyitás legfeljebb 21 pont. Balanced kézzel 12–14 vagy 18–19 (a 15–17 [1NT](#induló-licitek--részletes-táblázat), a 20–21 2NT). **Eloszlásos 21–22 HCP-vel**, ha a [2♣-hoz](#erős-2-treff-indulás) nincs meg a 9 ütés: 1-es nyitás, majd a második körben ugró új szín (jump shift, GF).<sup>✎</sup>
- **15–17 HCP, 5-3-3-2:** 1NT — 5 lapos nemessel is.<sup>✎</sup>
- **3. kézben** (két passz után): könnyített nyitás is lehet 10–11 HCP-vel, jó (2 honoros) 5-ös színnel — főleg, hogy a partnernek indulást mutass. A passzolt partner [Drury-vel](#drury-konvenció-passzolt-segítő) jelzi a fitet.<sup>✎</sup>
- **4. kézben** (három passz után): **Rule of 15** — HCP + a pikkek száma ≥ 15 → nyiss; ha kevesebb, passzold el a leosztást.<sup>✎</sup>

### Általános irányelvek

- Ha 5-ös nemes színed van, azzal indulsz.
- Ha 5+ van mindkét nemesből, **pikkel** indulsz (a második licitre kőr bemondásával jelzed).
- Ha 4-4 nem nemes, **káróval** indulsz (ha van 3 kárónál is több).
- Ha 3-3 nem nemes, **treffel** indulsz (convenient minor).

### Induló licitek – részletes táblázat

| Licit | Jelentés |
| :---- | :---- |
| 1♣ vagy 1♦ | 12–21 pont<sup>✎</sup> és minimum 3 lap a színben. A hosszabbal nyiss, ha azonosak, lásd fent. |
| 1♥ vagy 1♠ | 12–21 pont<sup>✎</sup> és minimum 5 lap a színben. A hosszabbal nyiss; azonos hossznál pikkel (kizárva az ellenfelet). |
| 1NT | Pontosan 15–17 pont és egyenletes eloszlás (min. 2 lap minden színből). Eloszlások: 4-3-3-3, 4-4-3-2, 5-3-3-2. |
| 1 valami → valami → 1NT (újrahívás) | 12–14 HCP.<sup>✎</sup> |
| 1 valami → valami → 2NT (ugrás) | 18–19 HCP, balanced. |
| Stop 2NT | 20–21 HCP, balanced. [Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2) + [transfer](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre) érvényben. |
| Stop 2♣ (!) | **22+ HCP balanced**, *vagy* **19+ HCP + 9+ playing trick** (eloszlásos kéz, „1 ütés hiányzik a gémhez"). A partnernek kötelező válaszolnia! Lásd: [Erős két treff indulás](#erős-2-treff-indulás). |
| Stop 2♣ → válasz → 2NT | 22–24 HCP, balanced.<sup>✎</sup> Stayman + transfer érvényben. |
| Stop 3NT | Pontosan 25–27 pont és egyenletes eloszlás.<sup>✎</sup> |
| Gyenge 2-es (Stop 2♦, 2♥, 2♠) | Pontosan 6-lapos adu színnel. Sebezhetőségtől függ: **Kedvezőtlen** (mi bellben, ők mansban) és **azonos** sebezhetőség = **6–10 pont**, **Kedvező** (mi mansban, ők bellben) = **5–10 pont**, agresszívebb. Ha a [Rule of 20](#the-rule-of-20) teljesül, 1-es szinten nyitunk.<sup>✎</sup> |
| Gyenge 3-as (Stop 3♣, 3♦, 3♥, 3♠) | 6–10 pont, erős (min. 2 figura) pontosan 7-lapos adu színnel. Ha a [Rule of 20](#the-rule-of-20) teljesül, 1-es szinten nyitunk.<sup>✎</sup> |

**Fontos megjegyzés a gyenge 2-esről és a [Rule of 20](#the-rule-of-20)-ról:** A Rule of 20 (HCP + két leghosszabb szín hossza ≥ 20) kizárólag az **1-es szintű nyitásokra** vonatkozik! A gyenge 2-es tisztán preempt jellegű licit.

**Mikor NE nyiss gyenge 2-est:**

- Ha megvan a Rule of 20-ad! (Pl. 11 HCP, 6-os pikk, 3-as treff = 11+6+3=20. Ezzel **1♠**-t kell nyitni, nem 2♠-t!)
- Ha a kezedben van „két sima ász" (two bare aces), például ♠A és ♣A egy gyenge, 6 lapos kőr mellett.
- Ha van egy „erős holdingod" egy külső színben (pl. egy 4 lapos KQJx mellékszín). A gyenge 2-es erejének a saját, megnevezett hosszú színéből kell jönnie, hogy a partner megfelelően tudjon dönteni az áldozásról vagy a gémről.

### The Rule of 20

> **Szabály:** Számold össze a HCP pontjaidat, és add hozzá a két leghosszabb színed hosszát. Ha az összeg legalább 20, **és 1-es szintű nyitásról van szó**, indulj el.

**Példa (Rule of 20 érvényesül):** ♠AQxxx ♥xx ♦KJxx ♣Jx → 11 HCP + 5 (pikk) + 4 (káró) = 20 → **nyiss 1♠-t**.

**Példa (NEM elég):** ♠Axxx ♥Qxx ♦KJxx ♣Jx → 11 HCP + 4 + 4 = 19 → **passzolj** (nincs hosszú szín, nincs eloszlás).

> ⚠️ A Rule of 20 csak az 1-szintű színes nyitásokat indokolja, gyenge 2-est, gyenge 3-ast, 1NT-t NEM!

### Az induló viszontválasza (miután a partner válaszolt – nem passzal)

| Licit | Jelentés |
| :---- | :---- |
| Új szín (1♣ → 1♥ → 1♠) | Legalább 4 lap és 12–20 pont.<sup>✎</sup> |
| Első szín emelése (1♣ → 1♥ → 2♣) | Hosszabb szín (nemes: 6+, nem nemes: 5+) és 12–16 pont. |
| Ugrás saját színben (1♣ → 1♥ → 3♣) | Erősebb kéz: 17–20 pont. |
| Partner színének emelése (1♣ → 1♥ → 2♥) | 4 lap a partner színéből és 12–16 pont.<sup>✎</sup> |
| Ugrás partner színében (1♣ → 1♥ → 3♥) | Erősebb kéz: 17–20 pont. |
| **Reverse** (1♦ → 1♠ → 2♥) | 17+ HCP, az első szín hosszabb, mint a második; **forcing** egy körig. Lásd: [Reverse Bidding](#21-game-forcing-és-reverse-bidding). |
| 1NT (1♣ → 1♥ → 1NT) | 12–14 pont, a partner színében nincs 4 lap, és nincs másik 4-lap színed az első szinten. |
| 2NT ugrással (1♣ → 1♥ → 2NT) | 18–19 HCP, balanced, nincs 4 lap a partner nemesében.<sup>✎</sup> |

---

## A Segítő szabályai (miután az Induló megnyitotta a licitet)

A Segítő (responder) az Induló partnere. Általában akkor válaszol, ha legalább 6 pontja van.

> 💡 **Általános irányelvek:**
> - Nem nemes nyitásra (1♣/1♦), ha 4+ lapod van nemes színből, mindig azzal válaszolj. Ha mindkét nemesből 4 lapod van, **kőrrel**.
> - Nemes nyitásra (1♥/1♠), ha 3+ lapod van a partner színéből, emelj egy szinttel (1♠ → 2♠), hogy megerősítsd a 8 lapos fitet. (De lásd: [Bergen raises](#bergen-raises)).
> - Ha 10 pontnál kevesebbed van, ne emelj 2-es szintre, kivéve ha a partner színét emeled, vagy a saját extrahosszú színedre licitálsz.
> - Egyes furcsa eloszlásnál 1NT-t kell mondani, hogy alacsony maradjon a licit.

### Semi-forcing 1NT (1M – 1NT)

Az 1♥ vagy 1♠ nyitásra adott **1NT** válaszunk (6–12 HCP) **Semi-forcing**. A nyitó elméletileg passzolhatja, de **csak és kizárólag** akkor, ha egy teljesen lapos (balanced), egyenletes minimuma van (12–13 HCP). Minden más, elosztásos vagy erősebb kézzel a nyitónak licitálnia kell.

> 💡 Ez különbözik a klasszikus „forcing 1NT" SAYC-tól, ahol a nyitó *mindig* köteles válaszolni. A semi-forcing kompromisszum: kényelmesebb, és a passzolt minimumokat (~2/3 esetében) sem viszik fel feleslegesen.

### A) Első válasz – ha az ellenfél NEM szólt közbe

Ezek a válaszok érvényesek tiszta licitsorozatban (Induló licitált, ellenfél passzolt vagy még nem volt szava).

#### Áttekintő táblázat

| Licit | Jelentés |
| :---- | :---- |
| 1. szinten új szín (1♣ → 1♥) | 4+ lap a színből és 6–16 pont, forcing (17+ ponttal: jump shift).<sup>✎</sup> |
| 2. szinten új szín, ugrás nélkül (1♥ → 2♦) | 4+ lap a színből (1♠ → 2♥: 5+ kőr) és 13+ pont, **game forcing**.<sup>✎</sup> *(Lásd: [2/1 Game Forcing](#21-game-forcing-és-reverse-bidding).)* |
| Ugrás új színben / Jump-shift (1♦ → 2♥) | Nagyon erős: 17+ pont és 4+ lap a színből. |
| Induló nemes színének emelése 2-es szinten (1♥ → 2♥) | 3+ lap a színből (nem 4!) és 6–9 pont. |
| Stop 3 nemes – Induló színének emelése (1♥ → 3♥) | Preemptív zárás! (Lásd: [Bergen Raises](#bergen-raises)). 0–5 pont, 4 lapos adu. |
| 3 lapos limit emelés (10–12 pont, 3 adu) | Előbb 1NT (semi-forcing), majd ugrás 3 nemesre: 1♥ → 1NT → 2♣ → **3♥**. Ha a nyitó passzolja az 1NT-t (12–13 balanced), az 1NT jó kontrakt.<sup>✎</sup> |
| Gémerős kéz 3 lapos fittel (13+) | 2/1 új szín, majd a nemes emelése (a késleltetett emelés 3 lapot mutat).<sup>✎</sup> |
| Ugrás 4 nemesre (1♥ → 4♥) | Gyenge (0–9 HCP), 5+ adu, eloszlásos, preemptív.<sup>✎</sup> |
| 1NT (1♠ → 1NT) | 6–12 pont (Semi-forcing). Nincs partner színében elég lap. 10–12 ponttal és hosszú saját színnel is ez a licit, a színt a következő körben mondod be.<sup>✎</sup> |

#### Inverted minor (csak nem nemes nyitásra)

> ⚠️ Csak akkor érvényes, ha az ellenfél NEM szólt közbe!

Az „inverted" lényege, hogy a sima emelés **erős**, az ugró emelés **gyenge** (preempt) – fordítva a természetes logikával:

| Licit | Jelentés |
| :---- | :---- |
| Erős sima emelés (1♣ → 2♣ vagy 1♦ → 2♦) | 10+ pont, legalább 4 lap támogatás, nincs 4 lapos nemes szín. Egy körig forcing. |
| Gyenge ugró emelés (1♣ → 3♣ vagy 1♦ → 3♦) | 0–6 pont, legalább 5 lap támogatás, nincs 4 lapos nemes szín. Preemptív. |
| 7–9 pont, alsó fit, nincs 4-es nemes | **1NT** (6–10 pont). 1♣ után 4+ káróval 1♦ is lehet.<sup>✎</sup> |
| 1♣ / 1♦ → **2NT** | 11–12 pont, balanced, nincs 4-es nemes, invitál 3NT-re.<sup>✎</sup> |
| 1♣ / 1♦ → **3NT** | 13–15 pont, balanced, nincs 4-es nemes, lezáró.<sup>✎</sup> |

#### Az induló viszontválaszai inverted minor sima emelés után

**1♣ → 2♣ után:**

![Induló viszontválaszai 1♣ – 2♣ után (inverted minor folytatás)](Pics/strong_clubs_raise_responses.png)

**1♦ → 2♦ után:**

![Induló viszontválaszai 1♦ – 2♦ után (inverted minor folytatás)](Pics/strong_diamonds_raise_responses.png)

#### Jacoby 2NT (segítőként, csak nemes nyitásra)

> ⚠️ Csak akkor érvényes, ha az ellenfél NEM szólt közbe!

Egy 1♥ vagy 1♠ nyitás után a segítő közvetlen 2NT licitje a **Jacoby 2NT** konvenció.

**Feltételek:**

- Segítőként, közvetlenül egy 1♥/1♠ nyitás után.
- 13+ pont és **4+ lap** támogatás az induló színéből (a [Bergen Raises](#bergen-raises) rendszerben a Jacoby 2NT 4 lapos fittel párosul!).
- Műlicit, Game Forcing. Slem érdeklődést jelez.

**Induló válaszai a 2NT-re:**

| Induló licitje | Jelentés |
| :---- | :---- |
| 3 szinten új szín | 0 vagy 1 lap a színből (rövidség). Ide tartozik az 1♥ → 2NT → 3♠ (pikk rövidség) és az 1♠ → 2NT → 3♥ (kőr rövidség) is. |
| 4 szinten új szín | Jó 5+ lapos mellékszín (2 a top 3 honorból).<sup>✎</sup> |
| 3 a saját nemes (1♥ → 2NT → 3♥, 1♠ → 2NT → 3♠) | 17+ pont, nincs rövidség, slem-érdeklődés.<sup>✎</sup> |
| 3NT | 15–16 pont, nincs rövidség.<sup>✎</sup> |
| 4 a saját nemes (4♥ / 4♠) | 12–14 pont, nincs rövidség — lezáró licit (sign-off).<sup>✎</sup> |

**A válaszok prioritása (általánosan):**

1. Először: erős 5+ lapos mellékszín bemondása (4-es szinten).
2. Aztán: egyke vagy színhiány jelzése (3-as szinten).
3. Ha egyik sincs: 4 nemes 12–14 ponttal, 3NT 15–16 ponttal, 3 nemes 17+ ponttal.<sup>✎</sup>

**Példa licitsorozat (Jacoby 2NT + Kickback):**

| Induló | Segítő |
| :---- | :---- |
| 1♥ (5+ kőr, 13–20 pont) | 2NT (4+ kőr, 13+ pont) |
| 3♣ (egyke/színhiány treffből) | 3♦ (cuebid: káró kontroll, slem-érdeklődés) |
| 3♠ (cuebid: pikk kontroll) | 4♠ ([Kickback 1430](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430): kőr adunál a 4♠ a kérdés) |
| 4NT (1. lépcső: 1 vagy 4 kulcslap) | ... |

#### Bergen Raises

Marty Bergen rendszere a **pontosan 4 lapos** nemes-supportot (fittet) fejezi ki, 1♥ vagy 1♠ nyitás után. Erősen épít a [Law of Total Tricks](#the-law-of-total-tricks)-re.

| Licit | Jelentés |
| :---- | :---- |
| 1M – 3♣ | Gyenge mass-emelés (6–9 HCP, **4 lapos adu**). Konstruktív, preemptív. |
| 1M – 3♦ | Invitáló mass-emelés (10–12 HCP, **4 lapos adu**). |
| 1M – 3M | Preempt zárás (0–5 HCP, **4 lapos adu**). Gyors szintemelés az ellenfél elnémítására. |
| 1M – 2NT ([Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra)) | Game Forcing (13+ HCP, **4+ lapos adu**). |

> 💡 A különbség a sima 2-es emeléshez (3 lapos!) képest: itt mindenhol 4 lapos a fit, így pontosabban tudjuk a Law of Total Tricks-szel a biztonságos szintet (9 adu → 3-as szint biztonságos).

> ⚠️ **Passzolt kézzel a Bergen nem él**: 10–11 ponttal 3 vagy 4 lapos fittel a [Drury 2♣](#drury-konvenció-passzolt-segítő) a licit.<sup>✎</sup>

### B) Első válasz – ha az ellenfél KÖZBESZÓLT

> ⚠️ Ha közbeszóltak, sok természetes licit jelentése megváltozik. Az [Inverted minor](#inverted-minor-csak-nem-nemes-nyitásra) és a [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra) NEM játszik közbeszólás esetén!

<a id="ellenfél-kontrázott--ez-is-közbeszólás"></a>
#### Az ellenfél kontrázott — ez **is** közbeszólás

**Fontos elv:** A takeout double **közbeszólásnak számít** (interference). Minden konvenció, ami közbeszólásra „lekapcsol", X-re is lekapcsol:

| Konvenció | Uncontested | Takeout double után |
| :---- | :---- | :---- |
| Inverted Minor | ✅ aktív | ❌ NEM aktív |
| Jacoby 2NT | ✅ aktív | ❌ NEM aktív (helyette: [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után)) |
| Bergen Raises | ✅ aktív | ❌ NEM aktív (helyette: [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) + módosított raise-struktúra) |
| 2/1 Game Forcing | ✅ aktív | ❌ NEM aktív — a 2-es szintű új szín 6–9 HCP, 5+ lap, NF (10+ ponttal előbb XX)<sup>✎</sup> |
| Semi-forcing 1NT | ✅ aktív | ❌ NEM aktív — az 1NT 6–9 HCP, balanced, NF<sup>✎</sup> |
| Stayman / Jacoby transfer (1NT után) | ✅ aktív | Lásd: [B) Válaszok 1NT-re, ha az ellenfél közbeszólt](#b-válaszok-1nt-indulásra-ha-az-ellenfél-közbeszólt) |

**A licit-konstrukció ilyenkor (1♥/♠ – (X) – ?):**

| Te licited | Erő | Jelentés |
| :---- | :---- | :---- |
| **PASSZ** | 0–5 | Nincs jó licit |
| **2 ugyanaz a szín** (2♥) | 6–9 | 3+ adu, **konstruktív** (NEM preemptív, mint közbeszólás nélkül!) |
| **3 ugyanaz a szín** (3♥) | 0–6 | 4+ adu, **preemptív** (defenzív) — *lényeg: 4+ lapos support, nem invitációs!* |
| **4 ugyanaz a szín** (4♥) | 0–7 | 5+ adu, shape-es, lezáró |
| **2NT** | **10+** | **Jordan 2NT** — 4+ adu, limit vagy erősebb (NEM GF: a nyitó minimummal 3♥-t mond).<sup>✎</sup> Lásd: [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után). |
| **XX (rekontra)** | **10+** | **NINCS 4+ adu** — penalty-irány, 1 körig F. Általában *deny*-eli a 4 lapos nemes-fit-et (ha lenne, Jordan 2NT vagy splinter lenne). 3 lapos fittel vagy saját színnel is ez a 10+ pontos licit; a fitet/színt a következő körben mutatod.<sup>✎</sup> |
| **1NT** | 6–9 | Balanced, nincs fit, NF<sup>✎</sup> |
| **Új szín 1-es szinten** (1♠) | 6–9 | 4+ lap, NF<sup>✎</sup> |
| **Új szín 2-es szinten** (2♣) | 6–9 | 5+ lap, NF (10+ ponttal előbb XX)<sup>✎</sup> |
| **Ugró új szín** (2♠) | 0–6 | 6+ lap, gyenge, preemptív<sup>✎</sup> |
| **Splinter** (dupla ugrás: 3♠, 4♣, 4♦) | 12–15 | 4+ adu, 0–1 lap a jelzett színben, gémerő<sup>✎</sup> |

> 💡 **Memóriasegítő — a „double a duma":**
> - **Direct raise = 6-9 HCP** (konstruktív, mint partner-tájékoztatás)
> - **Jump raise = 0-6 HCP, 4+ adu** (preemptív, ellenfél megnehezítése)
> - **2NT = Jordan, 10+ HCP, 4+ adu** (limit vagy erősebb)<sup>✎</sup>
> - **XX = 10+ HCP, NINCS fit** (penalty / büntetés keresése)
>
> Vagyis a 4 lapos fit **AKÁR gyenge, AKÁR erős** kézzel rögtön kiderül — ami információs előnyt jelent a partnerünknek a kompetitív kontra-átmenetekben.

<a id="negatív-kontra-a-standard-sayc-b-konvenció"></a>
#### Negatív kontra

A negatív kontra 6+ pontot ígér, és kifejezetten a be nem mondott nemes szín(ek)et mutatja:

- **Ha az ellenfél nemessel szólt közbe (pl. 1♦ – 1♥ – X):** A kontra *pontosan 4 lapos* hosszúságot ígér a másik nemesből (itt pikkből). Ha 5 pikked lenne, azt licitálnád, hogy 1♠.
- **Ha az ellenfél nemessel, kettes szinten szólt közbe (pl. 1♦ – 2♥ – X):** Ez is *pontosan 4 lapos* pikket ígér. (Mivel a 2♠ licit legalább 5 lapot és 10+ pontot ígérne.)
- **Ha az ellenfél alsó színnel szólt közbe (pl. 1♣ – 1♦ – X):** A kontra mindkét nemesből *pontosan 4-4 lapot* ígér.

*Ebből következik a fontos inferencia:* Ha az ellenfél 1♥-t vagy 2♥-t mondott, és a segítő kontrázni tudna (hogy 4 pikket mutasson), de ehelyett mégis licitálja a pikket (pl. 1♠ vagy 2♠), akkor a licitje **kőbe vésetten 5+ lapos** pikket ígér!

**Szinthatár és pontigény:**<sup>✎</sup> a negatív kontra **3♠-ig** érvényes. 1-es szinten 6+, 2-es szinten 8+, 3-as szinten 10+ HCP kell.

- **1♥ – (1♠) – X:** nincs „másik nemes": a kontra mindkét alsóból 4+ lapot ígér (vagy egy hosszú alsót, amivel a 2-es szint túl drága), 6+ HCP.<sup>✎</sup>
- **A nyitó folytatása:** természetes licit a legolcsóbb szinten (pl. a megígért nemes 4 lappal) = minimum; ugrás = extra (16+); az ellenfél színének licitálása (cuebid) = gémerő.<sup>✎</sup>
- **Szabad licit (free bid) közbeszólás után:** új szín 1-es szinten 6+ HCP, forcing; 2-es szinten 10+ HCP, egy körig forcing. Színes közbeszólás után a 2/1 nem GF.<sup>✎</sup>

<a id="kevert-emelés-mixed-raise"></a>
#### Emelés színes közbeszólás után (cuebid-emelés)

> 💡 **Miért nem Bergen?** A [Bergen Raises](#bergen-raises) (3♣ = 6–9 + 4-es fit, 3♦ = 10–12 + 4-es fit) **csak akkor működik, ha az ellenfél nem szólt közbe**. Amint közbeszóltak, a 3♣ / 3♦ már *cuebid* értelmezést kaphat (ha az volt az ellenfél színe), vagy a licittér más okból lefoglalt.
>
> **Egységes séma (színes közbeszólás és kontra után is ugyanaz):**<sup>✎</sup> a sima emelés 6–9 pont, az ugró emelés gyenge (preemptív), a 10+ pontos fittes kezet mesterséges licit mutatja — **színes közbeszólás után a cuebid**, [kontra után a Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után).
>
> **Memorizálási szabály:** *Bergen = közbeszólás nélkül, cuebid = színes közbeszólás után, Jordan 2NT = kontra után.*

**Példa:** Észak 1♥ — Kelet 2♣ — Dél ?

| Dél válasza | Jelentés |
| :---- | :---- |
| Passz | 0–5 pont, vagy nincs fit és nincs jó licit. |
| Szín emelése 2-es szinten (2♥) | 6–9 pont, 3+ kőr.<sup>✎</sup> |
| Ellenfél színének licitálása (3♣ cuebid) | 10+ pont, 3+ kőr, limit vagy erősebb. A nyitó minimummal 3♥-t mond, többel gémet; ha a segítő ezután is licitál, gémerős.<sup>✎</sup> |
| Ugró emelés (3♥) | 0–6 pont, 4+ kőr, preemptív.<sup>✎</sup> |
| Emelés 4-es szintre (4♥) | 0–7 pont, 5+ kőr, preemptív (eloszlásos).<sup>✎</sup> |

#### Jordan 2NT (4+ fit + 10+ HCP take-out double után)

**Helyzet:** Partnered nemest nyitott (1♥ vagy 1♠), és **a jobb ellenfeled take-out kontrázott**.

A SAYC-ben is így van: kontra után a 2NT nem természetes, hanem **limit vagy erősebb emelés** (Jordan / Truscott). A balanced, fit nélküli 10+ pontos kéz rekontrával indul.

| Te válaszod 1♥/♠ – (X) – ? után | Jelentés |
| :---- | :---- |
| **Passz** | 0–5 HCP, nincs jó licit |
| **1NT** | 6–9 HCP, balanced, nincs adu-fit (NF)<sup>✎</sup> |
| **2 ugyanaz a szín** (2♥) | 6–9 HCP, 3+ adu — *konstruktív* sima emelés |
| **2NT (Jordan)** | **10+ HCP, 4+ adu, limit vagy erősebb** — nem GF: a nyitó minimummal 3♥-t mond<sup>✎</sup> |
| **3 ugyanaz a szín** (3♥) | 4+ adu, 0–6 HCP, **preemptív** (defenzív emelés) |
| **4 ugyanaz a szín** (4♥) | 5+ adu, 0–7 HCP, shape-es, lezáró/preemptív |
| **Új szín 1-es szinten** (1♠) | 6–9 HCP, 4+ lap, NF<sup>✎</sup> |
| **Új szín 2-es szinten** (2♣/2♦) | 6–9 HCP, 5+ lap, NF — 10+ ponttal előbb XX<sup>✎</sup> |
| **Ugró új szín** (1♥ – (X) – 2♠) | 0–6 HCP, 6+ lap, gyenge, preemptív<sup>✎</sup> |
| **Splinter** (dupla ugrás: 3♠, 4♣, 4♦) | 4+ kőr, 0–1 lap a jelzett színben, 12–15 HCP<sup>✎</sup> |
| **XX (rekontra)** | **10+ HCP, NINCS 4+ adu** — penalty-irány, forcing 1 körig |

**Példa:**

| Lap | Te kezed |
| :---- | :---- |
| ♠ Q 4 | 2 pikk |
| ♥ K J 8 2 | 4 kőr |
| ♦ Q J 7 6 | 4 káró |
| ♣ K 8 5 | 3 treff |

**HCP:** 12. Partner 1♥ nyitott, jobb ellenfél X (takeout).

**Helyes licit:** 2NT (Jordan) — 12 HCP, 4 fit kőrben, limit vagy erősebb emelés. A partner minimummal 3♥-t mond, többel gémet, erős kézzel slem felé is tovább vihet.

> 💡 **Mire való a Jordan 2NT?** Egyszerre teszi nyilvánvalóvá a 4 lapos fit-et ÉS a limit+ erőt. Enélkül a 4 fitet 3♥ vagy 4♥ közvetlenül kellene mutatni — de azok preemptív stílusúak (gyenge). A 2NT az egyetlen „tiszta" konstruktív licit a 4 fittel.

> ⚠️ **Eredeti 2NT (balanced 13+, nincs fit)?** Erre most a **rekontrával + utólagos NT-vel** kell eljutni:
>
> ```
> 1♥ – (X) – XX – (Passz)
>  ?  – (Passz) – 2NT  →  balanced 13+, nincs 4 fit
> ```

---

## Válaszok az 1NT vagy 2NT indulásra

Az 1NT pontosan **15–17 pontot** és balanced eloszlást ígér. A 2NT **20–21 pontot**.

### A) Segítő válaszai 1NT indulásra (közbeszólás nélkül)

| Licit | Jelentés |
| :---- | :---- |
| Passz | 0–7 pont és nincs 5-ös nemes (→ [Jacoby](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre)) vagy 6-os minor szín (→ 2♠). |
| 2♣ ([Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2)) | 8+ pont (invitáló vagy game forcing), legalább egy 4-es nemes.<sup>✎</sup> Gyenge kézzel is: [Garbage / Crawling Stayman](#crawling-creeping-stayman-konvenció). GF 5-4 nemesekkel: [Smolen](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2). |
| 2♦ (Jacoby transzfer kőrre) | Bármilyen erő, legalább 5 kőr, partner mondja be a 2♥-t. Gyenge kézzel ezután passz (menekülés).<sup>✎</sup> |
| 2♥ (Jacoby transzfer pikkre) | Bármilyen erő, legalább 5 pikk, partner mondja be a 2♠-t. Gyenge kézzel ezután passz (menekülés).<sup>✎</sup> |
| 2♠ (Minor suit transfer) | Bármilyen erő, hatos hosszúságú nem nemes (minor) szín.<sup>✎</sup> A nyitó kötelezően 3♣-t mond; a válaszoló treffel passzol, káróval 3♦-ra javít. |
| 2NT | 8–9 pont, balanced eloszlás, invitál 3NT-re. |
| 3♣ ([Puppet Stayman](#puppet-stayman-konvenció-1nt--3-vagy-2nt--3)) | 10+ pont (game force), nincs 4-es nemes, de van 3 lapos nemes (5-3 fitet keres).<sup>✎</sup> |
| 3♦ | 6+ káró, jó szín (2 a top 3 honorból), invitál 3NT-re.<sup>✎</sup> |
| 3♥ / 3♠ | 6+ lapos nemes, slem-érdeklődés, forcing. (Slem-érdeklődés nélkül: transzfer, majd 4M, vagy Texas.)<sup>✎</sup> |
| 3NT | 10–15 pont, biztos a gém, nincs slem. Lezáró licit.<sup>✎</sup> |
| 4♣ (Gerber) | Ászkérdés. Lásd: [Gerber](#gerber-szanra-adott-ász--és-királykérdés). |
| 4♦ (Texas transfer kőrre) | 6+ kőr, partner mondja be a 4♥-t. |
| 4♥ (Texas transfer pikkre) | 6+ pikk, partner mondja be a 4♠-t. |
| **4NT** | **Kvantitatív meghívás 6NT-re.** (16–17 HCP). A nyitó 15 ponttal passzol, jó 16-tal vagy 17-tel 6NT-re emel.<sup>✎</sup> **NEM ászkérdés!** 1NT után az ászkérdés a 4♣ Gerber! |

#### Stayman, Smolen és Garbage Stayman konvenciók (1NT → 2♣)

A Stayman feltétele 8+ pont (invitáló vagy game forcing kéz is),<sup>✎</sup> célja a 4-4 nemes fit megtalálása. Azonban az 1NT → 2♣ sorozat két speciális elágazással is kiegészül:

**1. A Garbage Stayman (Szemét Stayman – Menekülés)**

Ha a segítőnek **nagyon gyenge** keze van (0–7 pont), de „rövid" a treffje (pl. 4-4-4-1, 4-4-5-0 vagy 5-4-4-0 káróval), az 1NT elbukna. A segítő elindítja a Staymant (2♣), és **a nyitó bármelyik válaszát passzolja** (2♦, 2♥ vagy 2♠ — mindegyik jobb, mint az 1NT).<sup>✎</sup>

- Ha mindkét nemesből 4+ lapja van, és a nyitó 2♦-t mondott, nem passzol, hanem **2♥-t** mond: ez a [Crawling Stayman](#crawling-creeping-stayman-konvenció) (a nyitó passzol, vagy 2♠-re javít).<sup>✎</sup>
- Gyenge kézzel egy 5-ös nemesből nem Staymant, hanem [transzfert](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre) mondunk.

**2. A Smolen Konvenció (Game Forcing 5-4 nemesek)**

Ha a segítőnek **Game Forcing** keze van (10+ pont) és **5-4 eloszlása** a nemesekben. (Nem indíthat Jacoby Transzfert, mert akkor a 4 lapos nemese elvész.)

- A segítő Staymant mond (2♣).
- Ha az induló bemond egy nemest (2♥/2♠) → Megvan a gém, emelünk.
- Ha az induló tagadja a nemest (**2♦**), a segítő **UGRIK a másik, RÖVIDEBB nemes színben** (3♥ vagy 3♠).
- *Jelentés:* A bemondott 3-as szintű színben 4 lapom van, a *másik* nemesben 5 lapom van, és Game Forcing vagyok! Az induló így tudni fogja a pontos 5-4 eloszlást, és ha van 3 lapos fitje az 5-ös színünkhöz, ő fogja azt bemondani, így az erős 1NT kéz lesz a rejtve maradó felvevő!

**Segítő válaszai – 1NT → 2♣ → 2♦ (Nincs 4-es nemes) után:**

| Segítő licitje | Jelentés |
| :---- | :---- |
| Passz | Garbage Stayman: 0–7 pont, rövid treff, a 2♦ jó helynek.<sup>✎</sup> |
| 2♥ | [Crawling Stayman](#crawling-creeping-stayman-konvenció): 0–7 pont, mindkét nemesből 4+. A nyitó passzol, vagy 2♠-re javít.<sup>✎</sup> |
| 2♠ | 5 pikk + 4 kőr, invitáló (8–9 pont).<sup>✎</sup> |
| 2NT | Nincs 5-ös nemes (csak egy vagy két 4-es), invitál 3NT-re. |
| 3♥/3♠ | **Smolen** konvenció: 4 lap a licitált nemesben, 5 lap a másikban. Game Forcing. |
| 3NT | Lezáró licit, nincs slem. |

<a id="crawling-creeping-stayman-konvenció"></a>
#### Crawling (Creeping) Stayman konvenció

**Mikor használjuk?**<sup>✎</sup> Ha 0–7 HCP-d van, és **mindkét nemesből legalább 4 lapod** van (4-4, 5-4 vagy 4-5). Elindítod a Staymant (2♣), és a nyitó válaszától függően:

**Crawling Stayman szekvencia:**

| Licit | Jelentés |
| :---- | :---- |
| 1NT – 2♣ – **2♥** – **PASSZ** | Megvan a 4-4 kőr fit, itt játszunk. |
| 1NT – 2♣ – **2♠** – **PASSZ** | Megvan a 4-4 pikk fit, itt játszunk. |
| 1NT – 2♣ – **2♦** – **2♥** | **Crawling**: gyenge (0–7), mindkét nemesből 4+. A nyitó (akinek nincs 4-es nemese) **passzol**, ha legalább annyi köre van, mint pikkje, és **2♠**-re javít, ha több pikkje van. |

> 💡 **A Crawling Stayman kulcsa:** a 2♦ utáni 2♥ nem 5 kőrt ígér, hanem azt mondja: *„Gyenge vagyok, és mindkét nemesből van 4 lapom. Válaszd ki, melyikben van több lapod."* Így a legrosszabb esetben is egy 4-3 vagy 5-3 nemes fitben játszunk, ami jellemzően jobb, mint 1NT 0–7 HCP-vel.

> ⚠️ **Konvenció-megegyezés szükséges!** A natural-Stayman játszók szerint az 1NT – 2♣ – 2♦ – 2♥ invitáló 5 kőrt jelent. Nálunk ez a gyenge Crawling; az 1NT – 2♣ – 2♦ – **2♠** pedig 5 pikk + 4 kőr, invitáló. Gyenge kézzel egy 5-ös nemesből [transzfert](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre) mondunk.

**Példa:**

| Lap | Te kezed |
| :---- | :---- |
| ♠ K J 8 6 | 4 pikk |
| ♥ Q 7 5 2 | 4 kőr |
| ♦ J 7 3 | 3 káró |
| ♣ 6 4 | 2 treff |

**HCP:** 7. Sebezhetőség mindegy.

```
Partner: 1NT
Te:      2♣ (Stayman, gyenge kézzel: Crawling)
Partner: 2♦ (nincs 4-es nemese)
Te:      2♥ (Crawling — gyenge, mindkét nemesből 4 lap; válassz!)
Partner: PASSZ (pl. 3 kőr, 2 pikk), vagy 2♠ (pl. 3 pikk, 2 kőr)

Ha a partner 2♥-t vagy 2♠-t mondott volna, passzolsz: megvan a 4-4 fit.
```

#### Puppet Stayman konvenció (1NT → 3♣ vagy 2NT → 3♣)

Feltételek:<sup>✎</sup>
- **1NT után:** 10+ HCP (game force), nincs 4-es nemes, de van 3 lapos nemes (a nyitó 5-ös nemesét keressük). 4-es nemessel [Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2).
- **2NT után:** 4+ HCP (gémerő); itt a Puppet a Stayman helyett is szól, mert a 4-4 fitet is megtalálja.

**Konvenció lényege:** A Puppet Stayman *5-ös* és *4-es* nemest is keres a nyitónál (a sima Stayman csak 4-est). Hasznos, amikor 5-3 fit-et szeretnél megtalálni.

**Lépés 1 – A nyitó válasza a 3♣-re:**

| Nyitó licit | Jelentése |
|---|---|
| **3♦** | "Van *legalább* egy 4-es nemesem (de nincs 5-ösöm)." |
| **3♥** | "5 kőröm van." |
| **3♠** | "5 pikkem van." |
| **3NT** | "Nincs 4+ lapos nemesem." |

**Lépés 2 – Ha a nyitó 3♦-t mondott (van valamelyikből 4 lap), a kérdező folytatja:**

| Kérdező licit | Jelentése |
|---|---|
| **3♥** | "*Pikkem* van 4 lap (nem kőröm!) — kérdezem, van-e neked 4 pikked." → ha a nyitónak van 4 pikk: **4♠**, ha nincs: **3NT** |
| **3♠** | "*Köröm* van 4 lap (nem pikkem!) — kérdezem, van-e neked 4 köröd." → ha a nyitónak van 4 kőr: **4♥**, ha nincs: **3NT** |
| **4♦** | "Mindkét nemesből 4 lapom van — mondd a 4-es nemesedet (4♥/4♠)."<sup>✎</sup> |
| **3NT** | "Nincs 4 lapos nemesem (csak 3 lapost kerestem), 3NT-ben játszunk."<sup>✎</sup> |

**Lépés 3 – Ha a nyitó 3♥/3♠-t mondott (5 lapos nemes), a kérdező folytatja:**

| Kérdező licit | Jelentése |
|---|---|
| **Egy szinttel emelés** (4♥/4♠) | 3+ lap fit, gémszint, nincs slam-érdeklődés |
| **3NT** | Nincs 3 lapos fit, NT-ben akarom játszani |
| **4♣ / 4♦** (pikk adunál a 4♥ is) | Slam-cue (kontroll), fit van |
| **Kickback** (kőr adunál 4♠, pikk adunál 4NT) | Ászkérdés<sup>✎</sup> |

> 💡 **Mikor használd?** 1NT/2NT nyitásra GF + esetleges 5-3 nemes fit-keresés. **Feltétel:** legalább egy 3+ lapos nemes.

#### Jacoby transzfer I. és II. (1NT → 2♦ kőrre, 1NT → 2♥ pikkre)

Feltétel: 5 vagy több lap a színben, **bármilyen erővel**<sup>✎</sup> (gyenge kézzel a transzfer után passz: ez a menekülés). Az erős kéz (nyitó) fogadja a transzfert (2♥/2♠), így ő lesz a felvevő.

**Lépés 1 – 1NT → 2♦ (kőr transzfer) után a nyitó válasza:**

| Nyitó licit | Jelentése | Mikor? |
|---|---|---|
| **2♥** | Sima elfogadás | Alapeset, bármilyen erő (15–17 HCP) |
| **3♥** | Szuper-elfogadás | Max (16–17 HCP) + 4 kőr<sup>✎</sup> |

**Lépés 2 – Ugyanez 1NT → 2♥ (pikk transzfer) után:**

| Nyitó licit | Jelentése |
|---|---|
| **2♠** | Sima elfogadás |
| **3♠** | Szuper-elfogadás: max (16–17 HCP) + 4 pikk<sup>✎</sup> |

**Lépés 3 – A válaszadó folytatása szuper-elfogadás után:**

| Válaszadó licit | Jelentése |
|---|---|
| Passz | Gyenge kéz (0–7), a maxod mellett sincs gém. |
| **4♥/4♠** | Lezáró gémben (signoff) |
| **4♣ / 4♦** (pikk adunál a 4♥ is) | Cuebid → slam-érdeklődés |
| **Kickback** (kőr adunál 4♠, pikk adunál 4NT) | [Ászkérdés](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430), a transzferelt nemes az adu<sup>✎</sup> |

**Szuper-elfogadás:** Ha a nyitónak 4+ lapja van a segítő nemeséből és maximuma (16–17 HCP), nem 2-es, hanem **3-as szinten** fogadja a transzfert. Ez biztat a 4-es szintű gémre.

### B) Válaszok 1NT indulásra, ha az ellenfél közbeszólt

<a id="1nt-kontra-utan"></a>
#### Ha a saját 1NT-nket kontrázzák

**Helyzet:** 1NT – (X) – ?<sup>✎</sup>

- **Minden ugyanúgy él**, mint közbeszólás nélkül: Stayman (2♣), transzferek (2♦ / 2♥), minor transzfer (2♠). Gyenge kézzel így menekülünk.
- **XX:** 9+ HCP, büntető szándék — nálunk van a pontok többsége; a nyitó passzol, az ellenfél menekülését kontrázzuk.
- **Passz:** 0–8 HCP, nincs 5-ös szín.

#### Az ellenfél kettes szinten szólt közbe – kontra

A kontra jelentése attól függ, milyen színnel szóltak közbe:<sup>✎</sup>

| Közbeszólás | A kontra (X) jelentése | Minden más |
|---|---|---|
| **(2♣)** | **Stayman** („ellopott licit"): 8+ HCP, legalább egy 4-es nemes — a nyitó úgy válaszol, mint a 2♣-ra | Ugyanúgy él, mint közbeszólás nélkül (transzferek is) |
| **(2♦), (2♥), (2♠)** | **Büntető**: 8+ HCP, jó lapok a közbeszólt színben | [Lebensohl](#lebensohl-1nt-közbeszólás-ellen); a Stayman szerepét a **cuebid** veszi át |

**Példa:**
```
1NT – (2♣) – X (Stayman, 8+ HCP, van 4-es nemes) – Passz
2♥ (nyitó: "van 4 kőröm") – Passz – 4♥ (gém)
```

#### Lebensohl 1NT közbeszólás ellen

> 💡 **Slow shows, fast denies.**

Példa licit kiindulás: 1NT – (2♥) – ?

Pont szerint:

- **0–7 pont (gyenge):** 2-es szintű szín (pl. 2♠), vagy 2NT → 3♣ → passz / a közbeszólt színnél alacsonyabb szín (pl. 3♦): lezáró.
- **Invitálási kéz (8–9 pont):** Lebensohl (2NT) után olyan szín bemondása, amit 2-es szinten is mondhattál volna (a közbeszólt színnél magasabb, pl. 3♠). Ígér 5+ lapot, invitálás.
- **10+ pont (game force):**
  - 3-as szinten új szín azonnal (Lebensohl nélkül, pl. 3♠): 5 a színből, GF.
  - **Közvetlen cuebid (3♥):** Stayman — 4 lapos másik nemes, **NINCS** stopper.<sup>✎</sup>
  - **Lebensohl → cuebid:** Stayman — 4 lapos másik nemes, **VAN** stopper.<sup>✎</sup>
  - Lebensohl → 3NT: **VAN** stopper, nincs 4 nemes.
  - Közvetlen 3NT: **NINCS** stopper, nincs 4 nemes.

**Helyzet:** 1NT – (2♥/2♠) – ?

**Alapszabály:** *Slow shows, fast denies* — a 2NT-en át menő (lassú) út stoppert mutat, a közvetlen (gyors) út tagadja.

**Az összes lehetséges licit:**

| A válaszadó licitje | Erő | Forcing? | Stopper? | Mit jelent? |
|---|---|---|---|---|
| **Passz** | 0–7 | NF | – | Nincs jó megoldás |
| **2-es új szín** (csak 2♥ után 2♠) | 0–7 | NF | – | 5+ lap, lezáró |
| **X (kontra)** | 8+ | – | – | **Büntető**: jó lapok a közbeszólt színben<sup>✎</sup> |
| **2NT** | 0–7 (gyenge), 8–9 (inv) **vagy** 10+ | Forcing 3♣-re | – | Lebensohl relay – a következő licit jelez |
| **3♣ / 3♦** (közvetlen) | 10+ | GF | – | 5+ lap, GF |
| **2NT → 3♣ → a közbeszólt színnél alacsonyabb szín** (pl. 3♦ a 2♥ után) | 0–7 | NF | – | **Lezáró**, 5+ lap (3♣ után passz = treff)<sup>✎</sup> |
| **2NT → 3♣ → a közbeszólt színnél magasabb szín** (pl. 3♠ a 2♥ után) | 8–9 | NF | – | **Invitálás**, 5+ lap |
| **3-as cue** (a közbeszólt szín, közvetlenül) | 10+ | GF | **NINCS** | Stayman: 4 lapos másik nemes<sup>✎</sup> |
| **2NT → 3♣ → cue** | 10+ | GF | **VAN** | Stayman: 4 lapos másik nemes<sup>✎</sup> |
| **3♥/3♠** (ha másik nemes, közvetlenül) | 10+ | GF | – | 5+ lap a másik nemesből, GF |
| **3NT közvetlen** | 10+ | – | **NINCS** | GF, nincs stopper, nincs 4-es másik nemes |
| **3NT Lebensohl után** | 10+ | – | **VAN** | GF, van stopper, nincs 4-es másik nemes |
| **4♣** | – | – | – | [Gerber](#gerber-szanra-adott-ász--és-királykérdés)<sup>✎</sup> |
| **4♠** (2♥ közbeszólás után) | 10+ | – | – | Természetes, 6+ pikk, lezáró gém<sup>✎</sup> |

**Memóriasegítő:**

```
                       1NT – (2♥) – ?
                            │
   ┌────────────────────────┼─────────────────────────┐
  0–7                      8–9                       10+
   │                        │                         │
  Passz, 2♠,           2NT → 3♣ → 3♠        ┌─────────┴──────────┐
  vagy 2NT → 3♣ →      (invit, 5+ pikk)     Közvetlen          2NT → 3♣ → …
  passz / 3♦                                (gyors = NINCS     (lassú = VAN
  (lezáró)                                   kőr stopper)       kőr stopper)
                                            3♥ = Stayman       3♥ = Stayman
                                            3NT                3NT
                                            3♠ = 5+ pikk, GF
```

<a id="valaszok-2nt-nyitasra"></a>
### C) Segítő válaszai 2NT nyitásra (20–21 HCP)

A teljes választábla:<sup>✎</sup>

| Licit | Jelentés |
| :---- | :---- |
| Passz | 0–3 pont |
| 3♣ ([Puppet Stayman](#puppet-stayman-konvenció-1nt--3-vagy-2nt--3)) | 4+ pont, 4 vagy 5 lapos nemes fitet keres (a Stayman helyett is) |
| 3♦ | Jacoby transzfer kőrre (5+ kőr) |
| 3♥ | Jacoby transzfer pikkre (5+ pikk) |
| 3♠ | Mindkét alsó (5-4 vagy jobb), slem-érdeklődés, GF |
| 3NT | 4–10 pont, lezáró |
| 4♣ ([Gerber](#gerber-szanra-adott-ász--és-királykérdés)) | Ászkérdés |
| 4♦ / 4♥ | Texas transzfer kőrre / pikkre (6+ lap), gémre |
| 4NT | 11–12 pont, kvantitatív meghívás 6NT-re (NEM ászkérdés) |
| 6NT | 13–15 pont, lezáró |

A 2♣ utáni 2NT-re (22–24) ugyanez a szerkezet, a pontsávok 2 ponttal lejjebb tolódnak.

---

## Válasz a gyenge 2-esre

A gyenge 2-es 5–10 pontot (sebezhetőségtől függően)<sup>✎</sup> és pontosan 6-lapos erős színt mutat. (Lásd a [pontos tartományokat](#induló-licitek--részletes-táblázat) sebezhetőség szerint.)

### A) Válaszok közbeszólás nélkül

| Licit | Jelentés |
| :---- | :---- |
| Emelés ugrással (2♥ → 4♥) | 4-es support és 0–5 pont. Preempt. |
| Szín sima emelése (2♥ → 3♥) | 3+ support, 6–14 pont. Preempt, nem invitáló.<sup>✎</sup> |
| Új szín (2♥ → 2♠) | 10–14 pont.<sup>✎</sup> Nincs supportod, legalább 5-ös hosszúság, egy körig forcing. |
| 2NT ([OGUST](#ogust--válaszok-az-induló-kérdésére-2--2nt--)) | 15+ pont, mesterséges kérdés: a nyitó kezének erejét és színének minőségét kérdezi. |

#### OGUST – válaszok az induló kérdésére (2♥ → 2NT → ?)

| Induló licitje | Jelentés |
| :---- | :---- |
| 3♣ | Gyenge kéz (5–7 pont), egy a top 3 honor közül a színében. |
| 3♦ | Gyenge kéz (5–7 pont), kettő a top 3 honor közül. |
| 3♥ | Jó kéz (8–10 pont), egy a top 3 honor közül. |
| 3♠ | Jó kéz (8–10 pont), kettő a top 3 honor közül. |
| 3NT | Jó kéz (8–10 pont), mindhárom top honor. |

### B) Ha a gyenge 2-esünkre közbeszólnak

Lásd: [Ha a saját gyenge 2-esünkre közbeszólnak](#gyenge-2-re-adott-takeout-double-után--lebensohl-relay).

---

## Erős 2 treff indulás

**Feltételek (legalább az egyik teljesüljön):**

- **22+ HCP**, balanced eloszlás (5-3-3-2 vagy lazább) — bár balanced kéznél 22–24 HCP-vel inkább 2♣ → 2NT a tisztább út, mint közvetlen 2NT (ami csak 20–21), VAGY
- **19+ HCP** + erős eloszlás (5+ lapos szín és/vagy 4-5 színhossz) + **9+ playing tricks** („1 ütés hiányzik a gémhez").
- **Határeset:** 18 HCP-vel is 2♣, ha megvan a 9 biztos ütés ([LTC](#lapérték-finomítás--ltc-és-zar-points) ≤ 4).<sup>✎</sup>
- A 2♦/2♥ válasz kivételével minden licit természetes és game forcing.

> 💡 **Mit jelent „1 ütés hiányzik a gémhez"?** Egy 4-major gémhez 10 ütés kell. Ha a saját kezedben (a partner segítsége nélkül!) látsz **9 biztos vagy szinte biztos ütést**, akkor a partnertől már csak **1 ütés** kell — ezt a kezet pedig veszélyes 1-es szinten megnyitni, mert a partner *passzolhatja* a sima 1-es nyitást. A 2♣ erős nyitás **kötelező válaszra szólít fel**, így biztosan nem maradsz 1-es szinten.

**Mi NEM erős 2♣ (gyakori tévedés):**

- ♠ AKQ54 ♥ AQ3 ♦ KQ2 ♣ 84 — **20 HCP, balanced (5-3-3-2)**, de balanced kéznél 2NT (20–21) a helyes! Ez **2NT (Stop)**.
- ♠ AQ8543 ♥ AKQ ♦ Q72 ♣ 4 — **17 HCP, 6-os pikk, ~7 playing trick**. Ez **1♠**, majd ugró 3♠ (17–20) a második körben (mert a kifelé 7 ütés *nem* 9). NEM 2♣.
- ♠ AKQ7654 ♥ AKJ ♦ 7 ♣ Q5 — **19 HCP, 7-es pikk, ~9 playing trick**. **EZ 2♣!** (A kéz önmagában szinte gémet játszik.)

### Válaszok a 2♣ indulásra (2♣ → ?)

| Licit | Jelentés |
| :---- | :---- |
| 2♦ | Negatív válasz, 4–7 pont, nem ígér kárót. Nem passzolható. |
| 2♥ | **Dupla negatív** válasz, 0–3 pont, nem ígér kőrt. Nem passzolható. |
| 2♠ | 8+ pont, 5-öt ígér a pikkből, game forcing. |
| 2NT | 8–11 pont balanced, vagy 8+ pont 4-4-4-1 (nincs 5 lapos szín); game forcing.<sup>✎</sup> |
| 3♣ / 3♦ | 8+ pont, 5-öt ígér a színből, game forcing. |
| 3♥ | 8+ pont, 5 kőrt ígér. |
| 3NT | 12–15 pont, balanced. |

### Az induló viszontválaszai a 2♦ negatív válaszra (2♣ → 2♦ → ?)

**Helyzet:** 2♣ (22+ HCP / 9+ ütés erős nyitás) – 2♦ (negatív/várakozó válasz) – ?

| Nyitó viszontválasz | Jelentés | Forcing? |
|---|---|---|
| **2♥** | 5+ kőr, 22+ HCP **vagy** ütésszám-nyitás | GF<sup>✎</sup> |
| **2♠** | 5+ pikk, 22+ HCP | GF<sup>✎</sup> |
| **2NT** | **22–24 HCP**, kiegyensúlyozott | Gyakorlatilag gémig: a 2♦ 4–7 pontot ígér<sup>✎</sup> |
| **3♣** | 5+ treff, 22+ HCP | GF |
| **3♦** | 5+ káró, 22+ HCP | GF |
| **3♥ / 3♠** | Ugró nemes — 8+ lapos szín / nagyon erős színes kéz (ritkábban: solid suit) | GF |
| **3NT** | **25–27 HCP**, kiegyensúlyozott — `gamble` jellegű (válaszadó passzolhat) | NF |
| **4♣ / 4♦** | Splinter / kétszínű (ritkán; gyakran 5-5-ös) | GF |
| **4♥ / 4♠** | Lezáró gém — solid 8-9 lapos szín | NF |

**Folytatás 2NT (22–24 bal) után:** Pontosan úgy, mint egy 2NT nyitás után — [Puppet Stayman](#puppet-stayman-konvenció-1nt--3-vagy-2nt--3) (3♣), Jacoby transzfer (3♦/3♥), stb. Mivel a 2♦ 4–7 pontot ígér, a válaszadó mindig gémre megy.

**Folytatás 3NT (25–27 bal) után:** Hasonló rendszer, de még magasabb szintről. A válaszadó kvantitatív 4NT-vel slam-érdeklődést jelez (26+ kombinált).

### Az induló viszontválaszai a 2♥ dupla negatív válaszra (2♣ → 2♥ → ?)

**Helyzet:** 2♣ – 2♥ (**dupla negatív**: 0–3 HCP, **nincs ász és nincs király**) – ?

> ⚠️ Ez a válasz egyértelműen lerontja a slam-esélyt — a nyitónak nem szabad túlságosan optimistának lennie.

| Nyitó viszontválasz | Jelentés |
|---|---|
| **2♠** | 5+ pikk, egy körig forcing (F1)<sup>✎</sup> |
| **2NT** | 22–24 HCP balansz — a partner gyakorlatilag passzolja, hacsak nem nagyon shape-es |
| **3♣ / 3♦** | 6+ lap, F1<sup>✎</sup> |
| **3♥** | 6+ kőr, F1 (a 2♥ válasz mesterséges volt, ez a nyitó saját kőrje)<sup>✎</sup> |
| **3♠** | 6+ pikk, F1<sup>✎</sup> |

> 💡 **F1 (egy körig forcing):**<sup>✎</sup> a 0–3 pontos válaszadó még egyszer licitál (pl. a nyitó színének emelése vagy a legolcsóbb licit), utána megállhattok gém alatt. A 2♦ (4–7) válasz után viszont minden színes viszontválasz GF.
| **3NT** | 25–27 HCP balansz — passzolható |
| **4♣ / 4♦** | Splinter / kontroll-cue (ritkábban) |
| **4♥ / 4♠** | Lezáró gém — solid 8+ lapos szín, slam nem reális |
| **4NT** | Kvantitatív 6NT-meghívás (a partner passzol) |

**Gyakorlati tanács:** dupla negatív után gondolj a gémben-marasztalás stratégiájára — slam-vadászat csak akkor, ha a kezed önállóan 11+ ütésű (pl. solid 8+ lapos szín + 2-3 oldalütés).

### Egyéb megfontolások az erős 2 treff után

**2/3NT pontjelzés:** bármilyen válasz után az induló 2NT/3NT/4NT licitje pontot jelez (22–24 / 25–27 / 28–30, stb.).

---

## 2/1 Game Forcing és Reverse Bidding

Ezek a modern standard versenybridge alapvető rendszerei.

### 2/1 Game Forcing (Kettő az egyre Game Force)

Ha a partner 1-es szinten nyit (1♦, 1♥, 1♠), és te **ugrás nélkül, 2-es szinten egy alacsonyabb rangú új színt** mondasz be, az azonnali **Game Forcing (GF)**.

- **Példák:** 1♠ → 2♣, 1♥ → 2♦, 1♠ → 2♥.
- **Ígér:** Minimum 13+ HCP (Game érték), 4+ lap a színben; az 1♠ → 2♥ 5+ kőrt ígér.<sup>✎</sup>
- **Előnye:** Mivel már a 2-es szinten kiderült, hogy biztosan gémig (vagy slemig) fogtok licitálni, onnantól kezdve egyetlen licit sem passzolható el gém alatt! Lassan, kapkodás nélkül mutathatjátok be a színeket, egykéket, fogásokat.

> 💡 Az 1♠ → 2♥ is 2/1 GF (a kőr alacsonyabb rangú a pikknél), de **5+ kőrt** ígér.<sup>✎</sup> 10–12 pontos kézzel, hosszú színnel nem 2/1-et mondunk, hanem [1NT-t (semi-forcing)](#semi-forcing-1nt-1m--1nt), és a színt a következő körben.

**Passzolt kézzel** a 2-es szintű új szín **nem GF**: 10–11 HCP, 5+ lap, NF. Fittel: [Drury](#drury-konvenció-passzolt-segítő).<sup>✎</sup>

<a id="nyito-2-1-utan"></a>
**A nyitó második licitje 2/1 után** (minden licit gémig forcing):<sup>✎</sup>

| Nyitó licitje (pl. 1♠ – 2♣ – ?) | Jelentés |
| :---- | :---- |
| Saját szín ismétlése (2♠) | 6+ lap, vagy 5 lap és nincs jobb licit (bármilyen erő) |
| Új szín (2♦, 2♥) | 4+ lap, természetes |
| A partner színének emelése (3♣) | 3+ lap (alsónál inkább 4), fit |
| 2NT | Balanced kéz (12–14 vagy 18–19), fogások a maradék színekben |
| Ugrás a saját színre (3♠) | Önálló, erős 6+ lapos szín (pl. AKQxxx), slem-érdeklődés |

**Gyors gém = gyenge (fast arrival):** ha már biztos a gém, a gémre ugrás minimumot jelez (nincs slem-érdeklődés), a lassú, alacsonyabb licit extra erőt és slem-érdeklődést. Pl. 1♠ – 2♣ – 2♠ – **4♠** = csak gém; 1♠ – 2♣ – 2♠ – **3♠** = fit és slem-érdeklődés.<sup>✎</sup>

**Erős jump shift (17+, pl. 1♦ – 2♥) folytatása:** GF, slem-érdeklődés. A nyitó természetesen folytat (saját szín ismétlése, új szín, a partner színének emelése 3 lappal, NT fogással). A jump shiftelő a második körben a kéz jellegét mutatja: saját szín ismétlése = önálló szín, emelés = fit, NT = balanced.<sup>✎</sup>

### Reverse Bidding (Fordított licit)

Mikor a nyitó a második licitjével **magasabb rangú színt mond be, mint az első**, ráadásul kettes szinten.

- **Példa:** Nyitó 1♣ → Segítő 1♠ → Nyitó **2♦**. (A káró magasabb rangú a treffnél; ha „normális" sorrendben lett volna bemondva, azt 1♦ nyitással kellett volna kezdeni.)
- **Ígér:** Minimum **17+ HCP**.
- **Eloszlás:** Az első szín (treff) MINDIG hosszabb, mint a második (káró), tehát 5+ treff és pontosan 4 káró.
- **Szabály:** A Reverse licit a segítő számára legalább 1 körig **forcing, tilos elpasszolni!**

> 💡 **Tipp:** 12–16 HCP-vel ne reverse-elj: ismételd az első színed, vagy balanced kézzel mondj 1NT-t (12–14).<sup>✎</sup> 17+ HCP-vel viszont KÖTELEZŐ reverse-elni (vagy 18–19 balanced kézzel 2NT-t ugrani), hogy a partner ne álljon meg gém alatt.

---

## Slamkereső konvenciók

Ha megegyezett az adu szín, a slam-keresés célja megállapítani a kulcslapokat (4 ász + az ADU KIRÁLY = **5 kulcslap**).

<a id="kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430"></a>
### Kickback (helyett 4NT!) – Roman Key Card Blackwood (RKC) ászkérdés – 1430

Mi **Kickback**-et játszunk (a Minorwood helyett is ezt alkalmazzuk egységesen)!

- **Lényeg:** Az ászkérdés (RKC) a megegyezett aduszín fölötti **legolcsóbb, következő licit a 4-es szinten**. Nem a hagyományos 4NT.
  - Ha ♠ az adu → **4NT** az ászkérdés.
  - Ha ♥ az adu → **4♠** az ászkérdés.
  - Ha ♦ az adu → **4♥** az ászkérdés.
  - Ha ♣ az adu → **4♦** az ászkérdés.
- Kickback-kérdés csak **megegyezett adu** után van.<sup>✎</sup> Megegyezés nélkül a 4NT természetes (szan után kvantitatív), a 4-es szintű dupla ugrás új színben pedig [splinter](#splinter-bids).
- **Cuebid a Kickback mellett:**<sup>✎</sup> a Kickback-licit alatti 4-es szintű színek cuebidek. A Kickback-licitre lefoglalt szín kontrollját a **4NT** mutatja (pl. kőr adunál a 4♠ a kérdés, ezért a pikk-kontroll = 4NT). Pikk adunál a 4NT maga a kérdés.

**Válaszok a Kickback ászkérdésre (1430 lépcsők):** A kérdő licittől számoljuk a „lépcsőket" felfelé.

| Lépcső | Jelentés (Kulcslapok száma) |
| :---- | :---- |
| 1. lépcső | **1** vagy **4** kulcslap (key card) |
| 2. lépcső | **0** vagy **3** kulcslap |
| 3. lépcső | **2** vagy **5** kulcslap, adu dáma NÉLKÜL |
| 4. lépcső | **2** vagy **5** kulcslap, adu DÁMÁVAL |

### Exclusion Blackwood

**Mikor használjuk?** Ha a partnerség megegyezett az aduban, de az egyik játékosnak **színhiánya (void)** van egy oldalszínben. Ilyenkor azt akarja megtudni: *„Hány kulcslapod van, NEM SZÁMÍTVA az én színhiányos színem ászát?"*

- **Hogyan licitáljuk:** Az adu megegyezése után egy **szokatlan, 5-ös szintű ugrás** egy új színben.
- **Példa (Egyszerű):** 1♠ – 3♦ ([Bergen](#bergen-raises) limit emelés, 4 pikk) – **5♣!** (Exclusion: „Pikk lesz az adu. Treff voidom van, mondd a kulcslapjaid a treff ász kivételével.")
- **Példa (Összetett):** 1♥ – 2NT (Jacoby) – 3♣ (treff rövidség) – 4♥ (minimum, sign-off) – **5♣!** (Az erős nyitó treff Exclusiont mond: a 3♣-mal jelzett rövidség valójában void.)
- **Válaszok:** A válaszoló a sima [1430 lépcsőket](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) használja, de úgy tesz, mintha az Exclusion szín ásza nem létezne a pakliban (ha mégis nála van, azt zérónak értékeli).

### Void válaszok 1430-ban

Ha a *segítőnek* van színhiánya (nem a kérdezőnek), és a voidot hasznosnak tartja, a Kickbackre a szokásos 1430-as lépcsők **fölött** jelezheti. A lépcsőket itt is a kérdő licittől számoljuk:<sup>✎</sup>

| Válasz | Jelentés |
| :---- | :---- |
| 1–4. lépcső | A szokásos [1430 válaszok](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) (void nélkül, vagy ha a void nem érdekes) |
| 5. lépcső | Páros számú kulcslap (2 vagy 4) + egy void valahol |
| 6-os szinten egy, az adunál alacsonyabb szín | Páratlan számú kulcslap (1 vagy 3) + void **ebben** a színben |
| 6 az adu színében | Páratlan számú kulcslap + void az adunál **magasabb** színben |

**Példa (kőr adu, Kickback = 4♠):** 4NT / 5♣ / 5♦ / 5♥ = a szokásos 1430; **5♠** = 2 vagy 4 kulcslap + void; **6♣ / 6♦** = 1 vagy 3 kulcslap + treff- / káró-void; **6♥** = 1 vagy 3 kulcslap + pikk-void. Pikk adunál (Kickback = 4NT) ugyanez: 5NT = páros + void, 6♣ / 6♦ / 6♥ = páratlan + void abban a színben.

### 5NT Specific King Ask (Királykérdés Kickback után)

Miután a Kickback-ből kiderült, hogy a partnerségnél megvan az összes kulcslap, a nagyslem lehetőségének vizsgálatára a kérdező **5NT**-t licitál (bármi is volt a Kickback szintje). Ez a **Specific King Ask**.

- **Válasz:** A segítő a 6-os szinten **bemondja azt a konkrét színt**, amelyikben a királya van (pl. 5NT → 6♦ = Káró királyom van).
- Ha több királya is van, a legolcsóbbat (legalacsonyabb rangút) mondja be.
- Ha *nincs* külső királya (az adu királyt már beszámoltuk a Kickback-be!), akkor egyszerűen visszatér az aduszín 6-os szintjére.

### Adu dáma megkérdezése RKC-ra érkezett válasz után

Az RKC-t licitáló megkérdezheti az adu dámát is a legolcsóbb új színnel. Válasz:

- **Adu szín visszahívása:** Nincs nálam.
- **5NT:** Itt a dáma ÉS nincs másik színből király.
- **Bármelyik nem adu szín:** Itt a dáma ÉS a licitált színből a király.

### Gerber (szanra adott) ász- és királykérdés

> 💡 A Gerber a szan utáni ászkérdés. Itt **4 ászt** számolunk, nem 1430-as kulcslapot (nincs megegyezett adu).<sup>✎</sup>

Közvetlenül a partner **természetes 1NT / 2NT** licitjére mondjuk: 1NT és 2NT nyitás, a 2♣ utáni 2NT / 3NT viszontválasz, és az 1NT overcall után.<sup>✎</sup> Cél: meg lehessen állni 4 vagy 5 szanon, ha nincs slem.

- A **4♣** a Gerber ászkérdés.
- Válaszok: 4♦ = 0 vagy 4, 4♥ = 1, 4♠ = 2, 4NT = 3.
- Az **5♣** a királykérdés (ugyanezzel a lépcsőszerkezettel).

> ⚠️ Ezért lett az [1NT – 4NT](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) kvantitatív (nem ászkérdés)!

### Ha közbeszóltak az ászkérdésre – DEPO

**DEPO = Double = Even, Pass = Odd.** Ha az ellenfél színnel szól közbe a kérdésre, a **kulcslapokat** (1430) számoljuk:<sup>✎</sup>

- **Kontra (X):** 0, 2 vagy 4 kulcslap (Páros – Even).
- **Passz:** 1, 3 vagy 5 kulcslap (Páratlan – Odd).

**ROPI – ha a kérdést kontrázzák:**<sup>✎</sup> Rekontra = 1. lépcső (1 vagy 4 kulcslap), passz = 2. lépcső (0 vagy 3), a következő licit = 3. lépcső, és így tovább.

### Cuebid – első- és másodkörös kontrollok

A slamkeresés gyakran nem csak ászról és királyról szól, hanem szinkronizált **kontroll-mutogatásról**, ami az [Italian-style cuebid](https://en.wikipedia.org/wiki/Cue_bid) része:

- **1. körös kontroll** = ász vagy void (az első ütésből 0 megy el).
- **2. körös kontroll** = király vagy szingli (az első ütésből 1 megy el, a másodikból már 0).
- **Italian-style cuebid:** 1. és 2. körös kontroll keverten mutogatható; ez különbözik a klasszikus, „csak 1. körös kontroll" amerikai stílustól.
- **Sorrend:** Az ász-egyezés (vagy adu-egyezés) után a **legalacsonyabb, még meg nem mutatott** kontrollt mutatjuk. Ha átugrunk egy színt, az azt jelenti, hogy abban nincs kontrollunk!

**Példa licitsorozat:**

| Induló | Segítő | Megjegyzés |
| :---- | :---- | :---- |
| 1♠ | 3♦ ([Bergen](#bergen-raises) limit emelés) | 10–12 HCP, 4 lapos pikk fit |
| 4♣ | | „Treff kontrollom van (ász vagy egyke)." |
| | 4♦ | „Káró kontrollom van; treffem nincs, vagy később mutatom." |
| 4♥ | | „Kőr kontrollom is van!" |
| | 4♠ | „Nincs több kontrollom, álljunk meg a gémnél." vagy 4NT (RKC, ha látom esélyét) |

> 💡 **Fontos:** Ha a partner cue-bid-et csinált egy színben, az implicit megegyezést jelent az aduban — onnan a folytatás bármilyen 4-es szintű cue-bid kontrollt ígér.

---

## Overcallok és kompetitív licitek

A cél, hogy kompetitív licit alakuljon ki: vagy nekünk érje meg játszani, vagy az ellenfelet rávenni magasabb szinten való megállásra.

<a id="áttekintő-pont-diagram"></a>
### Áttekintő pont-táblázat

**Az ellenfél nyitott, te következel** (pl. jobb oldali ellenfél: 1♦):<sup>✎</sup>

| Pont | Lapom | Licit |
| :---- | :---- | :---- |
| 0–7 | – | Passz |
| 6–10 | jó 6+ lapos szín | [Gyenge ugró overcall](#szín-bemondása-overcall) (pl. 2♠) |
| 8–15 | jó 5+ lapos szín | [Overcall](#szín-bemondása-overcall) 1-es szinten (2-es szinten: 11–15) |
| 10+ | 5-5 két színben | [Michaels cuebid / Unusual 2NT](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual) |
| 12–15 | rövid a nyitott szín, 3+ lap a többiből | [Takeout kontra](#take-out-double) |
| 15–18 | balanced, fogás a nyitott színben | [1NT overcall](#1nt-és-2nt-overcall) |
| 16+ | túl erős az overcallhoz | Kontra, majd saját licit ([Power double](#power-double-erős-kontra-16-hcp)): szín 16–18, 1NT 19–21, ugró 2NT 22–24 |

A partner válaszai: [overcallra](#advancer), [takeout kontrára](#take-out-double).

### Szín bemondása (overcall)

| Helyzet | Pont | Hossz | Szín-minőség | Megjegyzés |
|---|---|---|---|---|
| **1-es szintű overcall** (pl. 1♣ – 1♠) | 8–15 HCP<sup>✎</sup> | 5+ lap | 2 honor: KQxxx, AJxxx, KJTxx | Legszélesebb tartomány |
| **2-es szintű overcall** (pl. 1♠ – 2♣) | 11–15 HCP<sup>✎</sup> | 5+ lap (általában 6) | 3 honor vagy 6+ lap: KQJxx(x), AKxxxx | Diszciplináltabb |
| **Ugró overcall** (1♣ – 2♠) **gyenge** | 6–10 HCP | 6+ lap | Jó szín (2 honor) | Modern stílus: **gyenge ugrás** = preemptív |
| **1NT overcall** (1♣ – 1NT) | **15–18 HCP** | balansz | Stopper a közbeszólt színben | A felső sáv ≈ erős 1NT nyitás |
| **2NT overcall** (1♣ – 2NT) | – | – | – | **Unusual NT**: kétszínű (a 2 alsó / 2 alsó nem-licitált) |
| **Cue-bid overcall** (1♣ – 2♣) | 10+ HCP<sup>✎</sup> | 5-5 | – | **Michaels**: kétszínű, lásd [Michaels szakasz](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual) |
| **Take-out X** | 12–15 HCP | rövid a nyitott szín | – | A három másik szín támogatása |
| **Power double** (X, majd saját licit) | 16+ HCP | – | – | Túl erős az overcallhoz: [Power Double](#power-double-erős-kontra-16-hcp)<sup>✎</sup> |

**Példák:**

```
Jobb oldali ellenfél (RHO): 1♣
Te: KQ954 / 73 / KQT2 / 94  → 1♠ overcall (✓ 5 lap, 2 honor, 10 HCP)
Te: AQ7 / KJ7 / KJ87 / KQ9  → 1NT overcall (✓ 16 HCP, balansz, treff stopper)
Te: KQJT98 / 7 / Q3 / J842  → 2♠ gyenge ugró overcall (6 lap, 9 HCP)
```

**Általános feltételek:**

- **1-es szinten:** 8–15 HCP,<sup>✎</sup> jó 5+ lapos szín (általában 2 honor: pl. KQxxx vagy AJxxx).
- **2-es szinten:** 11–15 HCP,<sup>✎</sup> kiváló 5+ lapos szín (általában 3 honor vagy 6+ lap).
- **16+ HCP-vel** egyszínű kézzel is előbb kontra, majd a saját szín ([Power Double](#power-double-erős-kontra-16-hcp)).<sup>✎</sup>
- **Ugró overcall (1♣ – 2♠):** nálunk mindig **gyenge**: 6 lapos szín, 6–10 HCP — olyan, mint egy gyenge 2-es nyitás.<sup>✎</sup>

<a id="advancer"></a>
### Válaszok a partner overcalljára (advancer)

**Helyzet:** (1♦) – 1♠ – (passz) – **?** A partnered 8–15 HCP-vel, jó 5+ lapos színnel szólt közbe.<sup>✎</sup>

| Te licited | Pont | Jelentés |
| :---- | :---- | :---- |
| **Passz** | 0–5 | Nincs fit, nincs jó licit |
| **Sima emelés** (2♠) | 6–9 | 3+ adu |
| **Cuebid** (2♦, az ellenfél színe) | 10+ | 3+ adu, limit vagy erősebb — vagy bármilyen erős kéz; forcing |
| **Ugró emelés** (3♠) | 0–6 | 4+ adu, preemptív ([Law of Total Tricks](#the-law-of-total-tricks)) |
| **Emelés gémre** (4♠) | gyenge **vagy** erős | 5+ adu: preempt, vagy lezáró gém |
| **Új szín** (2♣, 2♥) | 8–12 | 5+ lap, természetes, **NF** |
| **Ugró új szín** (3♥) | 10–12 | Jó 6+ lapos szín, invitáló, NF |
| **1NT** | 8–10 | Balanced, fogás a nyitott színben |
| **2NT** | 11–12 | Balanced, fogás, invitál 3NT-re |
| **3NT** | 13+ | Fogás, lezáró |

**A közbeszóló folytatása a cuebid után** (pl. (1♦) – 1♠ – (P) – 2♦ – (P) – ?):

| Közbeszóló licitje | Jelentés |
| :---- | :---- |
| Saját szín a legalacsonyabb szinten (2♠) | Minimum (8–11), nincs extra — a partner limit kézzel passzolhat |
| Bármi más (új szín, ugrás, gém) | Extra erő (12+), gémre hajlandó |

**A közbeszóló folytatása új szín (NF) után:** passz, a partner színének emelése fittel, vagy a saját szín ismétlése 6 lappal.

**Ha az ellenfél közbeszól** (pl. (1♦) – 1♠ – (2♦) – ?): az emelések és a cuebid ugyanúgy, a **kontra responsive**: 8+ HCP, a két be nem mondott színből (itt ♣ + ♥) 4-4 lap, nincs pikk fit. Lásd: [Mikor takeout és mikor büntető a kontra?](#kontra-altalanos-szabaly)

**Más közbeszólások után:**
- **Gyenge ugró overcall után** (pl. (1♦) – 2♠): úgy válaszolsz, mint a [gyenge 2-es nyitásra](#a-válaszok-közbeszólás-nélkül) (emelés = preempt, új szín 10–14 F1, 2NT = Ogust 15+).
- **1NT overcall után:** úgy, mint az [1NT nyitás után](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) (Stayman, transzferek, Gerber).
- **Michaels után** (pl. (1♥) – 2♥ = pikk + egy alsó): 2♠ = pikket választom (gyenge); **2NT = melyik az alsód?**; 3♣ = „treff, ha az a színed, különben javíts 3♦-ra"; 3♠ = invit; 4♠ = gém. Alsó nyitás után ((1♣) – 2♣ = mindkét nemes) a jobbik nemest választod, ugrással invit.
- **Unusual 2NT után** ((1♠) – 2NT = két alsó): a jobbik alsót választod a legalacsonyabb szinten, ugrással (4♣/4♦) invit vagy preempt; az ellenfél színének licitálása (3♠) = gémerős kérdés.

### Take-out Double

12–15 (11+) pont, rövidség a nyitott színben, 3+ lap minden be nem mondott színből (16+ ponttal: [Power Double](#power-double-erős-kontra-16-hcp)). Ha a jobb oldali ellenfél passzolt, a partnernek **kötelező válaszolnia**, akár 0 ponttal is:<sup>✎</sup>

- **Legolcsóbb szín (ugrás nélkül):** 0–9 pont.
- **1NT:** 7–9 pont, balanced, fogás az ellenfél színében.<sup>✎</sup>
- **Ugrás színben:** 10–12 pont, invitáló.
- **2NT:** 10–12 pont, balanced, fogás az ellenfél színében.<sup>✎</sup>
- **3NT:** 13–15 pont, balanced, fogás az ellenfél színében.<sup>✎</sup>
- **Cue bid:** 13+ pont, Game Forcing.
- **Passz (büntető passz):** csak hosszú, erős lapokkal az ellenfél színében (pl. KQJ10x), amikor kontrázva akarjuk megbuktatni. Gyengeség miatt **nem** szabad passzolni!<sup>✎</sup>

**Ha a jobb oldali ellenfél közbeszól a kontra után,** a válasz már nem kötelező: 0–6 pont passz, 7–9 szín ugrás nélkül, 10–12 ugrás színben, 13+ cuebid.<sup>✎</sup>

### 1NT és 2NT overcall

| Licit | Jelentés |
| :---- | :---- |
| 1NT overcall (1♥ – 1NT) | 15–18 HCP, balanced, **biztos stopper** az ellenfél színében. Stayman + transfer érvényben (mint sima 1NT nyitás után). |
| 2NT overcall (1♥ – 2NT) | NEM természetes! [Unusual 2NT](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual) – két alsó szín. |
| Újranyitó (4.) helyzetben ugró 2NT (1♥ – passz – passz – 2NT) | Természetes, 19–21 HCP, fogás az ellenfél színében.<sup>✎</sup> |

### Power Double (Erős Kontra, 16+ HCP)

A standard 12–15 pontos Take-out Double mellett létezik a „Power Double" (16+ HCP-vel). Ennek ereje a *második körben* derül ki.

**Licitsorozat:** 1♦ (Ellenfél) – **Kontra (Te)** – Passz – 1♠ (Partner, gyenge 0–9) – Passz – **?**

**Második licited:**

- **Új szín (pl. 2♥):** 16–18 pont, erős 5+ lapos kőr.
- **1NT:** 19–21 HCP, balanced eloszlás, biztos fogás a káróban (az ellenfél színében).
- **2NT ugrással:** 22–24 HCP, balanced, fogás a káróban.
- **Partner színének emelése (2♠ vagy 3♠):** 16+ pont és minimum 4 lapos fitt a partner (pikk) színében.

### Take-out Double 4-es magasan

Ha az ellenfél 4♥-t (vagy 4♣-t, 4♦-t) nyit, a kontra **takeout** (12+ HCP, 0–2 a kontrázott színben, 3+ a többi színben).

> ⚠️ Ez NEM tisztán büntető — a partnernek el kell tudni dönteni passz / 4♠ / 5♣ / 5♦ között. **4♠ nyitás** ellen a kontra már büntető jellegű,<sup>✎</sup> mert a válaszhoz az 5-ös szintre kellene menni.

**Helyzet:** (4♥) – X – ?

| A kontra jellemzői (kontrázó) | Érték |
|---|---|
| HCP | **12+** (általában 14+) |
| Hossz a kontrázott színben | 0–2 lap |
| Hossz a többi 3 színben | **3+ minden színben** (ideális: 4-4-4-1, vagy 4-4-3-2 a doubletonnal az ő színükben) |
| Erő | Cooperative — *nem* tisztán büntető |

| Partner válasza (X-er partnere) | Mikor? |
|---|---|
| **Passz** | 4+ jó lap a kontrázott színben (penalty conversion) |
| **4♠** (4♥ X után) | 4+ pikk, 0–8 HCP |
| **5♣ / 5♦** | 5+ lap, 0–8 HCP |
| **4NT** | Kétszínű mutatás vagy "válassz a két alsóból" |
| **5♥** (4♥ X után, cue) | Kérdez slam felé / két-színű kéz |

> ⚠️ **4♠ nyitás esetén** a kontra már **penalty** — a partner 5-ös szinten tudna csak színt mondani, így a kontra inkább büntető szándékú, és a partner általában passzol.

| Helyzet | A kontra értelme |
|---|---|
| (4♥) – X | **Take-out** (cooperative) |
| (4♠) – X | **Penalty** (gyengébb takeout, vagy "kártyák", a partner általában passzol) |
| (4♣) – X | **Take-out**, 3-3-3 a többi színben |
| (4♦) – X | **Take-out** |

<a id="vedekezes-preempt-ellen"></a>
### Védekezés az ellenfél preemptje és erős 2♣-ja ellen

**Gyenge 2-es ellen** (pl. jobb oldali ellenfél: 2♥):<sup>✎</sup>

| Licit | Jelentés |
| :---- | :---- |
| **X** | Takeout: 13+ HCP (12 jó eloszlással), rövid kőr, 3+ lap a többiből. A partner [Lebensohl-lal](#b-válaszok-közbeszólás-esetén--lebensohl-gyenge-2-es-ellen) válaszol. |
| **Színes overcall** (2♠, 3♣, 3♦) | Természetes, jó 5+ (inkább 6) lapos szín, kb. 11–16 HCP |
| **2NT** | Természetes: 15–18 HCP, balanced, fogás a kőrben |
| **3♥** (cuebid) | Michaels: 5-5 pikk + egy alsó, erős kéz |
| **3NT** | Lezáró: hosszú futó szín, vagy erős balanced kéz fogással |

<a id="b-válaszok-közbeszólás-esetén--lebensohl-gyenge-2-es-ellen"></a>
#### Ha a partner kontrázta a gyenge 2-esüket – Lebensohl

Ha az ellenfél gyenge 2-est nyitott, és a partner takeout kontrát mondott, a Lebensohl relét használjuk.

**Helyzet:** **Ellenfél** gyenge 2-es nyitott → **partner** takeout-X → **ellenfél** passz → **te** válaszolsz, és pl. 8+ HCP-d van.

**Példa:** (2♥) – X – (Passz) – ?

| Te licited | Erő | Forcing? | Stopper? | Jelentése |
|---|---|---|---|---|
| **Passz** | – | – | – | Penalty pass (jó kőr-tartás) |
| **2♠** | 0–7 | NF | – | 4+ pikk, gyenge |
| **3♣ / 3♦** (közvetlen) | 8+ | F | – | 4+ lap, **konstruktív/inv+** |
| **2NT** | 0–7 | F | – | Lebensohl relay → 3♣ → kérdés/lezárás |
| **3♣ után gyenge folytatás** (passz / 3♦ lezárás) | 0–7 | NF | – | Gyenge kéz, menekülés |
| **3♥ (cue, közvetlen)** | 10+ | GF | Kérdez | "Stayman jellegű" — kérdezi a másik nemest / stoppert |
| **3♥ (cue, Lebensohl után)** | 10+ | GF | Kérdez | Ugyanaz, de van stopper-implikáció |
| **3NT** (közvetlen) | 10+ | – | NINCS | GF, nincs stopper |
| **3NT** (Lebensohl után) | 10+ | – | VAN | GF, van stopper |
| **3♠** | 10+ | GF | – | 5+ pikk, GF |

**Memorizálási szabály:** *„Cheap and fast = no stopper, slow via 2NT = stopper."*

**Gyenge 3-as ellen:** X = takeout (13+), szín = természetes, 3NT = lezáró. **4♥-ig a kontra takeout**, [4♠ ellen büntető](#take-out-double-4-es-magasan).

**Az ellenfél erős 2♣-ja ellen:** X = treff indulást kér (jó treff); színlicit = természetes, gyenge, zavaró (preemptív). A mesterséges válaszuk (pl. 2♦) kontrája az adott színben kér indulást.

<a id="kontra-altalanos-szabaly"></a>
### Mikor takeout és mikor büntető a kontra?

Általános szabály, ha egyik konkrét konvenció sem illik a helyzetre:<sup>✎</sup>

1. **Takeout**, ha a partner még nem licitált (csak passzolt), és az ellenfél színt mondott legfeljebb 4♥-ig.
2. **Büntető**, ha a partner már licitált (színt, szant vagy kontrát) — **kivéve**: [negatív kontra](#negatív-kontra-a-standard-sayc-b-konvenció) (3♠-ig), [support double](#support-double), responsive kontra (lent).
3. **Szan kontrája** (pl. az 1NT nyitásé) = büntető / erő (15+).
4. **Mesterséges licit kontrája** (Stayman, transzfer, cuebid, erős 2♣, ászkérdésre adott válasz…) = **indulásjelző**: ezt a színt hívd ki.
5. **4♠-tól felfelé** (és minden gém- vagy slemkontrakt kontrája) büntető.

**Responsive kontra:** a partner kontrázott vagy overcallozott, a harmadik ellenfél emelte a nyitó színét (3♠-ig) → a kontra 8+ HCP, és a be nem mondott színeket mutatja: nemes színük emelése után mindkét alsót, alsóé után mindkét nemest. Pl. (1♥) – X – (2♥) – **X** = „mindkét alsóból van 4 lapom, válassz!"

---

### Újranyitó kontra (Reopening Double)

**Mikor használjuk?** A licit kezd „elhalni" az 1-es szinten.

**Példa:** 1♣ – Passz – Passz – **X!**

- **Lényege:** Az induló partnere passzolt, azaz neki alig van pontja (0–5). Ez azt jelenti, hogy a mi oldalunkon megvannak a pontok (gyakran 20–22 pont együttesen), csak a te partnerednek olyan lapja volt (csapda passz, vagy nagyon lapos rossz eloszlás), amivel nem tudott rögtön közbeszólni.
- **Követelmény:** 8–14 pont és **rövidség** az ellenfél által megnyitott színben, hogy a partner bármit mond, jó legyen neked.
- **Válaszok a passzoló partner részéről:**
  - *Legolcsóbb szín bemondása:* Gyenge, továbbra sincs sok pontja (0–8).
  - *Ugrás színben:* Invitáló (9–11 pont).
  - *Passz:* Ez az úgynevezett **Büntető Passz (Penalty Pass)**. Akkor húzza meg a partner, ha az ellenfél induló színéből rettentő hosszú, gyönyörű lapja van, amivel alacsony szinten, kontrázva akarja megbuktatni a felvevőt!

**Kiegyenlítő (újranyitó) 1NT:** 1♥ – passz – passz – **1NT** = 11–14 HCP, balanced, fogás a nyitott színben. Erősebb balanced kézzel (15–18) előbb kontra, majd NT; az ugró 2NT 19–21.<sup>✎</sup>

### Support Double

Akkor jön szóba, ha:

1. Te nyitottál 1-es szinten, **bármilyen** színt.<sup>✎</sup>
2. A partner 1-es szinten új színt válaszolt (pl. 1♣ – Passz – 1♥).
3. Az ellenfél közbeszólt, de legfeljebb a partner színének 2-es szintjéig (pl. 1♠, 2♣, 2♦ vagy 2♥).<sup>✎</sup>
4. **A te X kontrád ekkor pontosan 3 lapos fittet ígér** a partner színében (a 4 lapos fit ugyanis 2♥-re emelést jelent).

**Példa:** 1♣ (Én) – Passz – 1♥ (Partner) – 1♠ (Ellenfél) – **X** = pontosan 3 kőröm van.

**Helyzet:** Te nyitottál → partner 1-szintű új színt válaszolt → ellenfél *közbeszólt a partner színe felé* → te döntesz.

**Példa-szekvencia:** 1♣ (én) – Passz – 1♥ (partner) – 1♠ (ellenfél) – **?**

| Lapok száma a partner színében | Helyes licit | Jelentés |
|---|---|---|
| **3 lap** | **X** (Support Double) | "Pontosan 3 köröm van" — bármilyen erő (12–20 HCP); extra erőt a következő körben mutatsz<sup>✎</sup> |
| **4 lap** | **2♥** | "4 kőr fit, minimum (12–14 HCP)" |
| **4 lap, erős** | **3♥** (ugró raise) | "4 kőr fit + max (15–17), invitációs" |
| **4 lap, GF** | **4♥** | Lezáró gém |
| **4 lap, slam-érdeklődés** | **Splinter** (3♠ pl.) | Rövidség + 4 kőr |
| **Nincs 3+ kőr** | Természetes licit (passz, 1NT, 2♣, 2♦ stb.) | Nincs fit<sup>✎</sup> |

> 📌 **Magyarázat:** Mivel a 2♥ emelés *garantáltan* 4 lapos fitet ígér (Support Double rendszerben), a X-kontra az egyetlen módja a 3 lapos fit közlésére. Enélkül a partner nem tudná megkülönböztetni a 3 és 4 lapos fit-et.

**Support Re-double (XX):** Ha az ellenfél *kontrázott* a partner válaszát (nem új színt mondott):
- **XX** = pontosan 3 lapos fit a partner színében
- **Raise (2♥)** = 4 lapos fit

<a id="two-suited-double"></a>
### Kontra az ellenfél kétszínű licitje ellen (Two-suited Double)

Olyan kontra, ami **két konkrét színt** ígér. Általában csak speciálisan megbeszélt szekvenciákban van értelme — pl. ellenfél [Cappelletti](#védekezés-1nt-indulás-ellen--cappelletti) 2♥ overcall-jára (kőr + alsó) a kontra büntető, vagy a Cappelletti 2♦ (nemesek) kontrázása nemes-bizonytalanságot jelez.

| Szekvencia | A X jelentése |
|---|---|
| **(1♣) – X – (XX) – ?** Te X-eltél = **takeout** (klasszikus) | Eredeti X: 12+, 3+ a többi színben |
| **(1NT) – X** | **Penalty / kártyák** (15+ HCP, főleg ász-király kombinációk) |
| **(1NT) – (2♣ Cappelletti, egyszínű) – X** | **Penalty** (ők egyszínűt jeleznek, te 4+ trefföt jelzel) |
| **(1NT) – (2♣ DONT, 5+ treff vagy 4-4 alsó-nemes) – X** | **Stayman/kártyák** (8+ HCP, 4-es nemes vagy büntetés) |
| **(1NT) – (2♦ Cappelletti, nemesek) – X** | **Penalty** (4+ káró) |
| **(1NT) – (2♥ Cappelletti, kőr+alsó) – X** | **Penalty kőrre** (4+ jó kőr: a közbeszólónak 5 kőre van, de mi is tartjuk a színt) |
| **(1NT) – (2♠ Cappelletti, pikk+alsó) – X** | **Penalty pikkre** (4+ pikk) |
| **1♥ – (2♥ Michaels, pikk+alsó) – X** | **Erőt mutat** (10+ HCP): büntetni szeretnék legalább az egyik színükben (pikk vagy az alsó)<sup>✎</sup> |
| **1♣ – (2♣ Michaels, nemesek) – X** | **"Kártyák"**, általában a kőr+pikk *ellen* |
| **1♥ – (X takeout) – XX** | Saját **erős XX**: 10+, nincs fit |
| **(1♥) – 1♠ – (2♥) – X** | **Cooperative / responsive** (8+, nem tudja mit, kérdezi a partnert) |

**A Two-suited double általános elve:** ha az ellenfél *kétszínű* konvenciót használ (Cappelletti, Michaels, DONT, Unusual NT), akkor a saját **X** kártyákat / büntetési szándékot mutat legalább az egyik színükre. A cuebidek jelentését Unusual 2NT ellen lásd: [Unusual vs Unusual](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual).<sup>✎</sup>

<a id="negatív-kontra-overcaller-partnereként"></a>
### Negatív kontra (a nyitó partnereként)

Lásd: [A Segítő szabályai – Negatív kontra](#negatív-kontra-a-standard-sayc-b-konvenció). Pontosan 4 lapos másik nemest ígér.

### Rekontra (erős)

Ha az ellenfél takeout double-t mondott a te nyitásodra, és te a partnered helyzetében vagy:

- **Rekontra (XX):** 10+ HCP, *nincs* támogatás a partner színéből. Egy körig forcing; a következő licit pozitívan jellemző (büntető szándék, ha még egy alacsony lapot ki tudsz adni).
- Egy körig kötelező, hogy a partner megszólaljon — a partner *nem* mondhat passzot, hacsak nem kontrázni akarja a hamarosan rákövetkező ellenfél licitet.

**A) Azonnali XX – az ellenfél kontrázta a partner nyitását**

**Helyzet:** Partner 1♥ – (X takeout) – Én ?

| Válaszadó licit | Erő | Jelentés |
|---|---|---|
| **Passz** | 0–5 | Nincs jó licit |
| **1♠ / 1NT / 2♣ / 2♦** | 6–9 | Természetes, NF; az 1NT balanced, a 2-es szintű szín 5+ lap<sup>✎</sup> |
| **2♥** (sima emelés) | 6–9 | 3+ kőr fit, konstruktív |
| **3♥** (ugró emelés) | 0–6 | 4+ kőr, preemptív (defenzív) |
| **2NT** (Jordan / Truscott) | 10+ | 4+ kőr fit, limit vagy erősebb (nem GF)<sup>✎</sup> |
| **XX (rekontra)** | **10+ HCP** | **Nincs 4 lapos fit**, forcing 1 körig — büntető szándékkal "védjük meg" |
| **2♠** (ugró új szín) | 0–6 | 6+ lap, gyenge, preemptív<sup>✎</sup> |
| **4♥** | gyenge, shape-es | 5+ kőr, preemptív |
| **Splinter (3♠, 4♣, 4♦)** | 12–15 | Rövidség + 4+ fit, gémerő<sup>✎</sup> |

**Az XX (rekontra) utáni folytatás:**

```
1♥ – (X) – XX – (Passz / 1♠ / 1NT / 2♣ / 2♦)
                       ↓
                  Most a NYITÓ folytatja:
                   ├─ Passz: "kontrázni szándékozom"
                   ├─ Új színű licit: extra hossz, jelez
                   └─ Saját szín ismétlése: 6+ lap
```

**B) Második kör – az ellenfél a partner válasza után szólt közbe**

**Helyzet:** 1♥ – Passz – 1♠ – (2♥ közbeszólás) – ?

| Nyitó (én) licitje | Jelentés |
|---|---|
| **Passz** | Minimum, kevesebb mint 3 pikk, nincs leírnivaló |
| **X** | **[Support Double](#support-double)**: pontosan 3 pikk<sup>✎</sup> |
| **2♠** | 4 lapos pikk-fit, minimum<sup>✎</sup> |
| **3♠** | 4 lapos pikk-fit + extra erő (invitáló)<sup>✎</sup> |
| **3♣ / 3♦** | Új szín, 4+ lap, F |

**C) Rekontra mint "kihívás" (SOS XX)**

**Helyzet:** Partnert *büntető-kontrázták*, és én *menekülni* akarok:

| Példa | Jelentés |
|---|---|
| 1NT – (X penalty) – ?? – (Passz) – **XX** | **SOS** (menekülés) — kérem a partnert, hogy válasszon szint |
| 4♠ – (X) – Passz – (Passz) – **XX** | **Konfidens** (extra erő, nincs ki kell mászni) |

**Memóriasegítő:**

- **Azonnali XX** (saját nyitásom után) = **10+ HCP, nincs fit, forcing 1 körig**.
- **SOS XX** (alacsony szinten — 1NT-n vagy 2-es szinten — büntető kontra után) = **menekülés** (gyenge, válassz színt!).<sup>✎</sup>
- **Gémszinten** (pl. 4♠ – X – passz – passz – XX) a rekontra magabiztos: „teljesítjük".<sup>✎</sup>

<a id="gyenge-2-re-adott-takeout-double-után--lebensohl-relay"></a>
### Ha a saját gyenge 2-esünkre közbeszólnak (kontra vagy szín)

**Helyzet:** Partner 2♥ (gyenge 2-es nyitás) – (X takeout) – Én ?

**Alapelv:** minden ugyanúgy, mint [közbeszólás nélkül](#a-válaszok-közbeszólás-nélkül), egy kiegészítéssel: a rekontra büntető szándékú.<sup>✎</sup>

| Válaszadó (partner) licitje | Erő | Forcing? | Jelentés |
|---|---|---|---|
| **Passz** | – | NF | Nincs fit, nincs jó licit |
| **3♥** (sima emelés) | 0–14 | NF | 3+ kőr, preempt, nem invitáló (kontra után gyengébb kézzel is érdemes emelni) |
| **4♥** | 0–5 **vagy** erős | NF | 4+ kőr, preempt — vagy erős kézzel lezáró gém |
| **Új szín** (2♠, 3♣, 3♦) | 10–14 | F1 | 5+ lap, nincs fit |
| **2NT** ([Ogust](#ogust--válaszok-az-induló-kérdésére-2--2nt--)) | 15+ | F | A nyitó ugyanúgy válaszol, mint közbeszólás nélkül |
| **XX (rekontra)** | 10+ | F1 | Büntető szándék, nincs fit: a menekülő ellenfelet kontrázni akarjuk |

**Ha színnel szólnak közbe** (pl. Partner 2♥ – (2♠) – Én ?):<sup>✎</sup>

| Licit | Jelentés |
| :---- | :---- |
| **X** | Büntető: jó lapok az ő színükben |
| **3♥ / 4♥** | Emelés, preempt (mint fent) |
| **Új szín** | 10–14 HCP, 5+ lap, egy körig forcing |
| **2NT** (ha van rá hely) | [Ogust](#ogust--válaszok-az-induló-kérdésére-2--2nt--), 15+ |

<a id="michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual"></a>
### Michaels cuebid, Unusual 2NT és a védekezés ellenük (Unusual vs Unusual)

**Michaels cuebid (pl. 1♣ – 2♣):** 5-5 a nemesekben (ha minor volt a nyitás), vagy 5-ös a másik nemes és 5-ös az egyik minor (ha nemes volt a nyitás). 10+ pont.

**Unusual 2NT (pl. 1♠ – 2NT):** A két leggyengébb be nem mondott szín (jellemzően a két minor) 5-5 lapos fittje. 10+ pont.

**Védekezés az Unusual 2NT ellen (Ha ők mondják ránk):**

**Példa:** Mi nyitunk 1♠-t, erre az ellenfél bemondja a 2NT-t (két alsó). A segítő válaszai:<sup>✎</sup>

- **Kontra (X):** Büntető szándék. 10+ HCP-je van, és legalább az egyik alsójukat meg tudja fogni. Az ellenfelek nagy zűrbe kerültek.
- **Alsó cuebid (3♣):** Limit vagy erősebb emelés a mi nemesünkben (3+ pikk, 10+). Ha a nyitónak nem tetszik, egyszerűen mond egy 3♠-t (Sign-off).
- **Felső cuebid (3♦):** Limit vagy erősebb kéz **5+ kőrrel** (a negyedik színnel), forcing.
- **3♥:** Természetes, 5+ kőr, versenyző (NF).
- **3♠:** Gyenge, versenyző emelés.

### Védekezés 1NT indulás ellen – Cappelletti

A Cappelletti (1NT nyitás elleni közbeszólás) válaszai és a megfelelő verseny-folytatás:

| Cappelletti overcall | Licit | Segítő válasza |
| :---- | :---- | :---- |
| Egyszínű kéz (11–14p) | **2♣** | A segítő kötelezően (Relay) **2♦**-t mond. Az overcaller erre bemondja az 5+/6+ lapos igazi színét. |
| Mindkét nemes (5-4 v. 4-5) | **2♦** | A segítő bemondja azt a nemest, amelyikből több van (Pass/Correct). Ha egyenlő (pl. 3-3), **2♥**-t mond. |
| Kőr és egy Alsó (5-5) | **2♥** | A segítő, ha szereti a kőrt, passzol. Ha gyűlöli (0-1 lap), **2NT**-vel megkérdezi, mi az alsó szín. |
| Pikk és egy Alsó (5-5) | **2♠** | Mint fent, pikk preferenciával. Gyűlölet esetén 2NT kérdezi az alsót. |

---

## Egyebek – egyéb konvenciók

Lásd:
- [The Rule of 20](#the-rule-of-20)
- [LTC és Zar Points](#lapérték-finomítás--ltc-és-zar-points)
- [Gyakori licitálási hibák](#gyakori-licitálási-hibák--anti-pattern-szekció)

---

## Ellenjáték (jelzések)

Mi az **upside-down** (fordított) jelzéseket használjuk: **a kicsi lap a pozitív üzenet**.

<a id="indulokartya"></a>
### Indulókártya

Melyik lapot hívjuk ki a választott színből:<sup>✎</sup>

| Lapom a színben | Ezt hívom ki | Példa |
| :---- | :---- | :---- |
| Honorsorozat (3 egymást követő lap, a legnagyobb honor) | A sorozat teteje | **K**QJx, **Q**JTx, **J**T9x |
| Belső sorozat | A belső sorozat teteje | K**J**Tx, K**T**9x, Q**T**9x |
| AK | Az ász | **A**Kxx |
| KQ (sorozat nélkül) | A király | **K**Qxx |
| Hosszú szín honorral (4+ lap) | A 4. legjobb lap | KJ7**3** → 3, Q96**4**2 → 4 |
| 3 lap honorral | A legkisebb | Kx**x** |
| Kicsik (3–4 lap honor nélkül) | A legnagyobb (*top of nothing*) | **9**63 |
| Doubleton | A nagyobbik | **K**x, **9**4 |
| A partner bemondott színe | 3 lapból honorral a legkisebb; honor-doubletonból a honor; kicsikből a legnagyobb | Q7**3**, **K**4, **8**52 |

- **Szan ellen** általában a leghosszabb színünkből (vagy a partner bemondott színéből) indulunk.
- **Színjáték ellen** jó lehet rövid színből (egyke, doubleton) indulni, hogy később lophassunk; színhiányból (void) nem lehet indulni. Ász alól színjáték ellen ne induljunk.
- **Rule of 11** (4. legjobb indulásnál): 11 mínusz a kihívott lap értéke = ennyi magasabb lap van a másik három kézben. A partner és a felvevő is használhatja.

### Attitude (upside-down)

Ha a **partner** indul vagy játszik ki egy színt, és én követem:

- **Bátorítás (encourage):** kicsi lap — „folytasd ezt a színt".
- **Elutasítás (discourage):** nagy lap — „ezt ne folytasd".<sup>✎</sup>

### Count (upside-down)

Ha a **felvevő** (vagy az asztal) játssza ki a színt:

- **Páros számú lap:** először a kicsit, majd a nagyobbat teszem.
- **Páratlan számú lap:** először a nagyot teszem.

### Suit-preference

Ha az attitude és a count is egyértelmű vagy felesleges (pl. a partner lopást kap, vagy a lejátszott szín sorsa már eldőlt):

- **Kicsi lap** = olcsóbb színre válts.
- **Nagy lap** = drágább színre válts.

<a id="elso-dobas"></a>
### Első dobás (ha nem tudok színt adni)

**Upside-down attitude dobás:**<sup>✎</sup> a dobott lap annak a színnek szól, amiből dobok.

- **Kicsi lap** = „ezt a színt kérem".
- **Nagy lap** = „ezt a színt nem kérem" (a partner a maradék színek közül választ).

<a id="jelzesi-prioritas"></a>
### Jelzési prioritás

1. A partner indul / játszik ki → **attitude**.
2. A felvevő vagy az asztal játszik ki → **count**.
3. Ha az előző kettő egyértelmű vagy felesleges → **suit-preference**.<sup>✎</sup>

---

## Slem- és game-erő megbeszélése

### The Law of Total Tricks

Kompetitív licitnél az aduszám határozza meg a biztonságos szintet (8 adu = 2-es szint, 9 adu = 3-as szint, stb.). Segít a gyors preempt kizárásoknál és a [Bergen Raises](#bergen-raises) rendszerben.

> **Total Tricks ≈ Total Trumps** (mi + ők együtt). Pl. ha nálunk 9 pikk + náluk 9 kőr van, akkor összesen ~18 ütés lehet a két felvételen együtt. Ha ők 9-et visznek kőrben, mi is kb. 9-et pikkben — ennek megfelelően 3♥ ellen 3♠-ig érdemes versenyezni, 4♠-ig nem.

<a id="drury-konvenció-passzolt-segítő"></a>
### Drury Konvenció (Passzolt segítővel)

Ha 3. vagy 4. helyen ülsz, a partnered nyithat egy „könnyített" (10–11 pontos), taktikai 1♥ / 1♠ licittel. Ha te már passzoltál (tehát max 11 pontod van), de van **3+ lapos fited** a nemesében és invitáló (10–11) kezed, **nem emelhetsz rögtön 3-as szintre**, mert el fogtok bukni, ha a partner könnyített nyitást csinált!

**Megoldás: A Reverse Drury (2♣)**

- A passzolt segítő **2♣** válasza a nemesre: *„Partner, 10–11 pontom van és 3+ támogatásom."*
- A nyitó válasza a 2♣-re:
  - **2♦:** *„Igazi, teljes értékű nyitásom van (12+ pont), mehetünk Gémre!"*
  - **A saját nemesének megismétlése (2♥/2♠):** *„Bocs, ez csak könnyített nyitás volt, álljunk meg itt, nincs Gém."*

**Passzolt kézzel más is változik:**<sup>✎</sup>
- A [Bergen](#bergen-raises) nem él: 10–11 ponttal 3 vagy 4 lapos fittel egyaránt a 2♣ Drury a licit.
- A 2-es szintű új szín nem GF: 10–11 HCP, 5+ lap, NF.
- A sima emelés (6–9) és az 1M–3M preempt marad.

### Western Cue bid (Stopper-kérés)

Mikor a licit során egyértelmű, hogy **3NT** a célunk, de van egy „veszélyes" szín az ellenfélnél, amiben nincs fogásunk (stopperünk), a legokosabb, amit tehetünk: **Licitáljuk be az ellenfél színét!**

- **Példa:** Észak 1♠ – Kelet 2♣ – Dél 2♦ – Nyugat Passz – Észak **3♣!**
- **Jelentés:** *„Partner, a te káróddal és az én pikkemmel 3NT a gémünk, de NINCS treff stopperem. Neked van?"*
- **Válasz:** Ha van stoppere, mond 3NT-t. Ha nincs, folytatja a licitet (pl. bemondja Észak pikkjét).
- **Fontos különbségtétel:** A Western Cue mindig egy *későbbi, reagáló* fázisban történik. Ha *azonnal*, az első adandó alkalommal licitálod rá az ellenfél színére a saját licitjét (pl. 1♥ – 2♥), az a [Michaels cuebid](#michaels-cue-bid--unusual-2nt-vs-védekezés-unusual-vs-unusual) (két színű 5-5).

### Splinter bids

**Dupla ugrás új színben:** egy van a licitált színből (singleton vagy void), 4+ lap a partner színéből és 12–15 HCP.<sup>✎</sup> Gémerő, slem kutatás. Erősebb kézzel: [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra).

**Példa:** 1♠ → 4♦ = „4 pikkem van, 12–15 HCP, és káróból egykém vagy színhiányom van."

> ⚠️ **Vigyázat:** A splinter ász szingli (pl. ♦A egyedül) gyakran *rossz* hír, nem jó: a duplikálódik az értékkel (az ász már a HCP-ben szerepel, a shortness pedig még +2 pont). Ilyen kéznél splinter HELYETT inkább szín bemondás, vagy direkt [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra) érdemes.

### Fourth suit forcing (Negyedik szín forcing)

Cél: ne kelljen a negyedik szín ismerete nélkül 3NT-t játszani – mondj valami extrát a shape-edről. Feltétel: legalább 13 pont segítőként (GF).

---

## Pontozás

<a id="sebezhetőség-vulnerability--licitkezdő-szerint"></a>
### Sebezhetőség (vulnerability)

**Chicago (baráti asztalnál, 4 leosztásos kör):**<sup>✎</sup> a sebezhetőség a leosztás körön belüli sorszámától függ.

| Leosztás a körben | Osztó (ha Észak kezd) | Sebezhetőség |
| :---- | :---- | :---- |
| 1. | North (N) | mindenki mans |
| 2. | East (E) | az osztó párja (E/W) bell, N/S mans |
| 3. | South (S) | az osztó párja (N/S) bell, E/W mans |
| 4. | West (W) | mindenki bell |

**Versenyen és online (BBO, Into Bridge): a tábla sorszáma szerint, 16-os ciklusban.**<sup>✎</sup> Az online felület mindig kiírja; a 17. tábla ugyanaz, mint az 1., és így tovább.

| Tábla | Osztó | Sebezhetőség | | Tábla | Osztó | Sebezhetőség |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | N | senki | | 9 | N | E/W |
| 2 | E | N/S | | 10 | E | mindenki |
| 3 | S | E/W | | 11 | S | senki |
| 4 | W | mindenki | | 12 | W | N/S |
| 5 | N | N/S | | 13 | N | mindenki |
| 6 | E | E/W | | 14 | E | senki |
| 7 | S | mindenki | | 15 | S | N/S |
| 8 | W | senki | | 16 | W | E/W |

### Ütésenkénti pontok

| Vállalás | Ütésenkénti érték |
| :---- | :---- |
| Nem nemes (♣, ♦) | 20 pont/ütés |
| Nemes (♥, ♠) | 30 pont/ütés |
| Szan (NT) | Első ütés: 40 pont; további ütések: 30 pont |

### Bónuszok teljesítésért (mans / bell)

| Vállalás | mans (nem sebezhető) / bell (sebezhető) |
| :---- | :---- |
| Sima (nem game, azaz partial) | 50 / 50 pont (résrekord) |
| Game prémium (Mans / Bell) | **300 / 500 pont** |
| Kis slem prémium (a game bónuszon FELÜL) | **500 / 750 pont** |
| Nagy slem prémium (a game bónuszon FELÜL) | **1000 / 1500 pont** |

### Bukás ütésenként

**Kontra nélkül:** 50 (mans) / 100 (bell) pont/ütés.

**Kontrázott bukás:**

| Bukás (ütés) | Nem sebezhető (mans) | Sebezhető (bell) |
| :---- | :---- | :---- |
| 1. ütés | 100 | 200 |
| 2. ütés | 200 | 300 |
| 3. ütés | 200 | 300 |
| 4. és további | 300 / ütés | 300 / ütés |

**Rekontrázott bukás:** a fenti kontra-értékek **duplázódnak** (100 → 200, 200 → 400, 300 → 600).

### Kontra hatása

- Megduplázza az alap ütések és a bukások értékét. Teljesítéséért 50 pont jár (**insult bonus**), sebezhetőségtől függetlenül.<sup>✎</sup>
- **Nem** duplázza a gém-, kis- és nagyszlem-prémiumokat.

### Rekontra hatása

- Négyszerezi az alap ütések értékét, a bukásokét a kontrázott érték kétszeresére emeli. Teljesítésért 100 pont jár, sebezhetőségtől függetlenül.<sup>✎</sup>
- **Nem** négyszerezi a gém-, kis- és nagyszlem-prémiumokat.

<a id="tobbletutesek"></a>
### Többletütések

| Többletütésenként<sup>✎</sup> | Nem sebezhető (mans) | Sebezhető (bell) |
| :---- | :---- | :---- |
| Kontra nélkül | ütésérték (20 / 30) | ütésérték (20 / 30) |
| Kontrázva | 100 | 200 |
| Rekontrázva | 200 | 400 |

---

## Játékmenet alapok

### Impassz (finesse)

Tipikusan figura-lyuk kijátszása/kijátszatása.

**Direkt impassz:**
Az ellenfél indul alacsony, beleteszed a dámádat. Ha az ellenfél kijön a királyával, ásszal viszed → bukta a királyt. Ha nem jön ki a királlyal, akkor elviszed a dámával, és megmarad az ászod… vagy bukod, de versenyen ezt mindenki megjátssza, és mindenki elbukik, tehát nincs probléma.

**Indirekt impassz:**
A partnered színnel indul a királyod felé. A közöttetek lévő ellenfél vagy beleteszi az ászát (üt, és felnő a királyod), vagy nem teszi bele (és a királyod viszi az ütést). Így mindenképp győztesen hozod ki a királyod.

### Hogyan nyitunk

- **Szan ellen:** a leghosszabb színből a 4. legjobb lap, vagy honorsorozat tetejéből (pl. KQJx).
- **Színjáték ellen:** gyakran jó rövid színből (egyke, doubleton) indulni, hogy később lophassunk; doubletonból a nagyobbik lappal. A partner bemondott színét általában érdemes kihívni.
- Részletesen: [Indulókártya](#indulokartya).

### Osztás és lejátszás

- **Osztás:** óramutató járásával megegyezően, 1-1 laponként, 13-13-13-13 lapot.
- **Lejátszás:** aki a licitet nyerő párosból a nyertes színt (vagy szant) először játékba hozta, az lesz a felvevő. A partnere lesz a terítő (asztal). A felvevőtől balra ülő ellenfél hív először; az asztal lepakol, és onnan folytatja a felvevő.

---

<a id="lejátszási-taktikák"></a>
# 🎴 Lejátszási taktikák

> Ez a fejezet az új r3.0 verzió legnagyobb bővítése. A bridge lejátszási oldalának ismerete legalább annyira fontos, mint a licit. Az alábbi 11+ technika gyakorlatilag minden komolyabb szerződésnél felmerül.
>
> **Ajánlott források:**
> - [mapiano.com/coup.htm](https://www.mapiano.com/coup.htm) – Coup-ok és defenzív technika.
> - Hugh Kelsey: *Squeeze Play in Bridge* — a klasszikus.
> - Kelsey & Ottlik: *Adventures in Card Play* — haladó squeeze és coup tartalom.
> - Reese: *The Expert Game* — counting és inferencia.

## Endplay (kényszerkijátszás)

**Lényeg:** Az ellenfelet olyan helyzetbe kényszerítjük (throw-in), hogy bármit játszik, ütést ad nekünk – vagy az adusora tetejét, vagy a saját stopper-színünket vezeti (esetleg ruff-and-discard-ot ad).

**Tipikus elemek:**

- **Throw-in card:** az a lap, amellyel beadjuk az ellenfelet (pl. ász vagy király kihajítva neki).
- **Endplay-állás:** az ellenfélnek csak olyan színe maradt, amelyikbe vezetni neki *rossz*.
- **Eliminációs lejátszás:** a „semleges" színek (pl. dupla-dupla) kihúzása, hogy ne tudjon mibe „menekülni".

### Példa endplay (elimináció és beadás)

**Szerződés:** 6♠ Dél. **Indulás:** ♣Q.

```
                  ♠ K J 10 5      ← asztal (Észak)
                  ♥ A 4 3
                  ♦ K J 4
                  ♣ K 3 2
♠ 6 4                             ♠ 3 2
♥ Q J 10 9                        ♥ 8 7 2
♦ Q 8 7                           ♦ 9 6 5 2
♣ Q J 10 9                        ♣ 8 7 6 5
                  ♠ A Q 9 8 7     ← felvevő (Dél)
                  ♥ K 6 5
                  ♦ A 10 3
                  ♣ A 4
```

11 biztos ütésünk van (5 pikk, 2 kőr, 2 káró, 2 treff). A 12. a ♦Q-n múlik: kétirányú impassz (a ♦J-vel Kelet, a ♦10-zel Nyugat ellen) — ez csak 50%. Endplay-jel 100%:

1. A ♣A-val ütünk, aztán két kör adu (♠A, ♠K): az ellenfél adui elfogynak.
2. **Elimináció:** ♣4 a ♣K-hoz, a harmadik treffet (♣3) Délen lopjuk. Most egyik kézben sincs treff, de mindkettőben van még adu.
3. ♥A, ♥K, majd a harmadik kőrrel **beadjuk** a védőt (itt Nyugat üt).
4. Nyugat bármit hív, nekünk jó:
   - **kárót:** kicsit teszünk, és a végén a lehető legkisebb nyerő lappal ütünk — a ♦Q-t nem kell kitalálni, 3 káróütés;
   - **kőrt vagy treffet:** *ruff-and-discard* — az egyik kézben lopunk, a másikból eldobunk egy kárót, a harmadik kárót pedig lophatjuk.<sup>✎</sup>

**Tanulság:** Az endplay azt csinálja, hogy az ellenfél *kényszer-fineszt játszik magától*, így a finesz nem 50%-os, hanem 100%-os lesz.

## Squeeze – általános alapelvek

Squeeze játéknál egy ellenfél két (vagy több) színt egyszerre nem tud védeni, és valamelyiket „elfelejteni" kényszerül.

### Alapfeltételek (BLUE-CASH-szerű mnemonika)

1. **Count rectification (ütésszám-igazítás):** Az ütésszám pontosan 1-gyel kevesebb legyen, mint a kívánt cél. Ha 12 ütés kell, az ellenfélnek pontosan 1 ütése maradjon (az ún. „one trick short" pozíció). Gyakran szándékosan kiadunk egy korai ütést erre.
2. **Two threats (két fenyegetés):** Két különböző színben olyan kártyánk legyen, amely ütést érne, ha a megfelelő ellenfél kiengedi (pl. egy nem-magas „bezárt" lap, ami pontosan akkor üt, ha a védő eldobja a stopperét).
3. **Communication (átmenet):** A fenyegetésekhez vezető átmenet végig megmaradjon — különben a fenyegetés akkor sem üt, ha a védő eldobta a védő kártyáját.
4. **Squeeze card:** Az a lap, amelyet játszva az ellenfél kénytelen valamit eldobni. Általában a legolcsóbb hosszú szín utolsó lapja, ami már senkit sem érint, csak az ellenfelet, akit szorítunk.

> 💡 **Egyetlen kulcsmondat:** „**Ha az ellenfélnek 1 ütése maradhat, és én 2 fenyegetést tartok két különböző színben, akkor a squeeze card lejátszása után az ellenfélnek dönteni kell — és minden döntése rossz.**"

## Simple squeeze

**Egy ellenfél, két szín, egy fenyegetés mindkét színben.** A legalapvetőbb squeeze típus.

### Példa (pozicionális squeeze)

Szan szerződés, 3 lap van hátra, Dél hív, és mindhárom ütés kell (biztos ütés csak kettő: ♣A, ♥A).

```
              ♥ A 4
              ♦ J              ← asztal: mindkét fenyegetés itt (♥4, ♦J)
♥ K Q                     ♦ 9 8
♦ Q                       ♣ 10
              ♣ A              ← squeeze card (felvevő)
              ♥ 3
              ♦ 2
```

A ♣A-ra Nyugat dob, és csak utána az asztal:<sup>✎</sup>

- Ha **kárót** dob (♦Q), az asztal a ♥4-et dobja, és a ♦J nyerő lett: ♥3 az ♥A-hoz, majd a ♦J — mindhárom ütés a miénk.
- Ha **kőrt** dob (♥Q), az asztal a ♦J-t dobja; ♥3 az ♥A-hoz, a ♥K leesik, és a ♥4 nyer.
- Bármit dob, **squeezed!**

### Pozicionális vs. automatikus squeeze

- **Pozicionális:** csak az egyik védő ellen működik. A fenti példa csak Nyugat ellen jó, mert az asztal Nyugat dobása *után* dönt. Ha ugyanezek a lapok Keletnél lennének, az asztalnak előbb kellene dobnia, és egy ütés elveszne.
- **Automatikus:** bármelyik védő ellen működik — pl. ha az egyik fenyegetés a squeeze card kezében van, és az asztalnak van egy fölösleges (eldobható) lapja.

## Vienna coup

A Vienna coup **előkészítő technika**: a squeeze előtt szándékosan lehívunk egy ászt, és ezzel *magassá tesszük* a védő királyát. Erre akkor van szükség, ha a felvevő kezében álló ász **blokkolja** a fenyegetést: a squeeze után nem tudnánk egyszerre lehívni az ászt és átjutni a fenyegetést tartó kézbe.<sup>✎</sup>

### Klasszikus Vienna pozíció (csak a kőr szín)

```
                  ♥ Q x       ← fenyegetés (asztal)
♥ K x (Nyugat)
                  ♥ A         ← felvevő: az ász blokkol
```

1. A squeeze card előtt **lehívjuk a ♥A-t** (Vienna coup). Nyugat ♥K-ja ezzel magas lesz.
2. Nyugatnak a végéig őriznie kell a ♥K-t a ♥Q ellen — a ♥K „foglalt lap" lett, és a blokk is megszűnt.
3. A squeeze card (másik színből) lejátszásakor Nyugat nem tudja egyszerre megtartani a ♥K-t és a másik szín őrét.

> 💡 **Mnemonika:** „**Cash the ace, then squeeze.**" Az ász lehívása nem ütést ad fel, hanem a védő királyát teszi szorítható, foglalt lappá.

## Double squeeze

**Mindkét ellenfél squeeze-elve.** Van egy közös szín, amelyet csak az egyik ellenfél tud védeni, és két másik szín, amelyek külön-külön a másik ellenfelet érintik.

### Példa

Szan szerződés, 3 lap van hátra, Dél hív, mindhárom ütés kell (biztos ütés: ♣A, ♦A).

```
              ♠ J              ← fenyegetés Nyugat ellen
              ♦ A 3            ← közös fenyegetés (♦3) a belépővel (♦A)
♠ K                       ♥ K
♦ Q 5                     ♦ K 4
              ♣ A              ← squeeze card
              ♥ J              ← fenyegetés Kelet ellen
              ♦ 2
```

- A ♣A-t játsszuk. **Nyugat** dob először:
  - ha a ♠K-t dobja, az asztal ♠J-je nyerő lett (az asztal a ♦3-at dobja): ♦2 az ♦A-hoz, ♠J;
  - ha kárót dob, az asztal a már értéktelen ♠J-t dobja, és most **Kelet** szorul.
- **Kelet** a ♥K-t és a ♦K4-et nem tarthatja meg egyszerre: ha a ♥K-t dobja, a ♥J nyer; ha kárót dob, a ♦A után (mindkét védő királya / dámája leesik) a ♦3 lesz nyerő.<sup>✎</sup>

## Criss-cross squeeze

**Egyazon ellenfél, két fenyegetés, mindkét fenyegetés A-x-szel a felvevőnél vagy dummyban (azaz „blokkolt").** Mindkét oldalon szükség van [Vienna coup](#vienna-coup)-szerű előkészítésre, de **átlósan**: a kezünkben lévő ász a dummy fenyegetését szabadítja fel, és fordítva.

Tipikus kép: mindkét kézben van egy ász az egyik színben és egy fenyegetés (pl. dáma) a másikban, az egyik védő pedig mindkét királyt tartja. A squeeze card után a felvevő a védő dobásától függően hívja le a megfelelő ászt, és jut át a nyerővé vált dámához.<sup>✎</sup>

A nehézség a kommunikáció: meg kell tartanunk az átmenetet *mindkét* oldalra ahhoz a kézhez, ahol épp a felszabadított fenyegetés van. Néha ez a squeeze card kezében lévő alacsony lapnyi átmenet.

> 💡 Általánosabb tanulság: a criss-cross gyakran „könnyebbnek tűnik", mert csak 1 védőre kell figyelni, de **a játék sorrendje kritikus**.

## Trump squeeze

**Adujáték végén az aduszín maga az egyik fenyegetés / lehívó eszköz.** Általában akkor működik, ha:

- A felvevő kéz vagy dummy aduja még el tud venni egy oldalszínű ütést (ruff fenyegetés).
- Az ellenfél vagy az adut őrzi (nem dobja), vagy az oldalszín fenyegetést – egyszerre nem mehet.

### Lényeg

A trump squeeze-ben az egyik fenyegetés **lopással** valósul meg: a védőnek egy színben annyi lapot (vagy olyan magas lapot) kell tartania, hogy azt a színt egy lopással ne lehessen magasra hozni, és közben egy másik színt is őriznie kell. Az utolsó aduk lehívásakor (ezek a squeeze card-ok) valamelyiket fel kell adnia: vagy a másik szín fenyegetése nyer, vagy egy lopással magasra hozzuk a színét.<sup>✎</sup>

> 💡 Ezért a trump squeeze-hez a végállásban **kell még adunk** a lopáshoz, és át kell tudnunk jutni a magasra hozott laphoz.

## Strip squeeze

A strip squeeze (más néven **squeeze-without-the-count**) az endplay és a squeeze hibridje. Akkor használjuk, amikor a count *nincs igazítva* (nem 1 ütés híján vagyunk), és nem tudunk count-rectification-t csinálni (pl. az ellenfél már mindenét lehívta volna), de a védő egyik tartózkodó lapja olyan, hogy ha eldobjuk neki, akkor neki kell beadnia magát egy endplay-jel.

### Lényeg

A védő egyszerre kénytelen:

1. **Egy fenyegetést védeni** (hagyományos squeeze fenyegetés), VAGY
2. **Egy „menekülő" lapot megtartani**, ami kvázi egy throw-in kard — mert ha eldobja, akkor a felvevő tudja őt egy endplay-jel megadóztatni.

Ha eldob 1-et → simán üt a fenyegetés. Ha megtart 1-et → endplay-be hajtjuk.

### Példa

Szan szerződés, 4 lap van hátra, Dél hív, és 3 ütés kell (biztos ütés: ♥A, ♠A). A pikk-impassz nem megy: a ♠K Nyugatnál ül, a ♠AQ *után*.

```
              ♠ 3 2
              ♣ 4 3            ← asztal
♠ K 5                     ♦ 9 8 7 6
♣ A K
              ♥ A              ← squeeze card
              ♠ A Q
              ♣ 2              ← beadó lap
```

A ♥A-ra Nyugat dob:<sup>✎</sup>

- Ha **pikket** dob (♠5), a ♠K egyedül maradt: a ♠A leejti, a ♠Q is nyer.
- Ha **treffet** dob (♣K), a ♣2-vel beadjuk: Nyugat a ♣A-val üt, és pikket kell hívnia a ♠AQ-ba.
- Mindkét esetben 3 ütés. Ha a ♥A előtt adnánk be, Nyugat lehívná mindkét treffet, és Délnek egy nyerőjét kellene eldobnia — ezért kell előbb a squeeze card: az „lecsupaszítja" (strip) Nyugat kijátszható lapjait.

> 💡 A strip squeeze rendkívül elegáns, mert nem kell elkölteni az „1 trick short" pozíciót — viszont az ellenfél tartózkodó kártyáit pontosan kell ismernünk.

## Compound squeeze

**Több (általában 3) fenyegetés egyetlen szekvenciában, ahol az első squeeze a védőt egyik oldalon kényszeríti dobásra, ami felszabadít egy második squeeze-t** ugyanazon (vagy másik) védő ellen. Ritka, de tankönyvi „kombinált" trükk.

Praktikusan: az első squeeze card lejátszása után a védő szorult helyzetbe kerül, és a kötelező dobás felfedi a kéz pontos struktúráját. A felvevő azonnal kihasználja egy második squeeze-szel.

## Guard squeeze

**Egy védő egyszerre kénytelen védeni egy fenyegetést ÉS megtartani egy „őr" lapot** (general-purpose guard), ami a partnerét óvja egy finesztől. Mindkettő nem fér el a kezében — squeeze!

### Lényeg

Nyugatnak egyszerre kell őriznie egy fenyegetést (pl. a treffben) és egy kis „őr" lapot egy másik színben, amely nélkül **Kelet** királya impasszba kerülne. A squeeze card-ra valamelyiket el kell dobnia: ha a treff-őrt dobja, a treff fenyegetés nyer; ha az őr lapot, a felvevő sikeresen impasszolja Kelet királyát.<sup>✎</sup>

## Trump coup

**A felvevőnek adu-villája van (pl. ♠AQ) a védő ♠K-ja mögött, de az asztalon nincs adu, amivel impasszolhatna.** A trump coup lényege: a felvevő a saját aduit lopásokkal lerövidíti, hogy a végén pontosan a villája maradjon, és az asztalról hív — a védőnek a felvevő *előtt* kell adut tennie.<sup>✎</sup>

**Tipikus elemek:**

- **Adurövidítés:** a felvevő kezében pontosan annyi adu maradjon, ahány a mögötte ülő védőnél — ehhez szándékosan lopunk a hosszú kézben.
- **Belépők:** az utolsó ütések előtt az asztalon kell lennünk.
- **Pozíció:** a védő az asztal után, de a felvevő előtt üljön (itt Kelet).

### Klasszikus példa (adu: pikk, 2 lap van hátra)

```
              ♥ 4 3            ← asztal hív (nincs adu)
♦ 8 7                     ♠ K 9
              ♠ A Q            ← felvevő
```

Ha Délről kellene pikket hívni, Kelet ♠K-ja ütést kapna. Az asztalról kőrt hívunk: ha Kelet a ♠9-cel lop, a ♠Q-val felülütünk, és a ♠A is nyer; ha a ♠K-val, az ♠A üti, és a ♠Q nyer. Mindkét ütés a miénk.

## Coup en passant

**A felvevő egy oldalszín lehívásával kvázi „elsétál" az ellenfél magas aduja mellett**: az ellenfél vagy felüt aduval (akkor a felvevő aduja érvényesül később), vagy nem üt fel (akkor az oldalszín ütést kapjuk).

Klasszikusan a [trump coup](#trump-coup) egy enyhébb változata. „Passzban" = mintegy elhalad.

## Loser-on-loser play

**Egy oldalszín kiadó ütésére saját kiadónk eldobása** – látszólag ostobaság, valójában taktikai okokból:

- **Endplay előkészítése:** a „rossz" ellenfelet kiválasztjuk, ki üssön; a kezét megfosztjuk biztonságos exit-kártyától.
- **Adusplit elkerülése:** ha a partner aduvágna ránk, és ezt elkerülnénk, kiadóval „helyettesítve" elveszítjük az ütést, de az adusort megtartjuk.
- **Communication megőrzése:** az ellenfél által nyitott színben elsült ütésünket nem akarjuk üríteni, mert utána nem tudnánk visszamenni a saját kezünkre.

### Példa loser-on-loser

Szerződés 4♠. Nyugat lehívja a ♥A-t és a ♥K-t, majd harmadik kőrt hív. Az asztalnak már nincs kőrje; ha kis aduval lopnánk, Kelet felülüthetne. Helyette **az asztalról egy treff-kiadót dobunk**: a harmadik kőrütést úgyis elvesztettük volna, a treff-kiadó pedig elment vele — egy vesztőt cseréltünk egy vesztőre, és nem adtunk felülütést.<sup>✎</sup>

## Dummy reversal

Az alap-stratégia szerint a rövid adu-kézben lopunk (az a többletütés), és a hosszú adu-kézzel húzzuk ki az adut. A **dummy reversal** fordított: **a hosszú adu-kézben lopunk** többször, és a rövid adu-kéz (jellemzően az asztal) erős aduival húzzuk ki az ellenfél aduit.<sup>✎</sup>

- Akkor érdemes, ha a rövid adu-kézben jók az aduk (pl. KQJ), és a hosszú adu-kéz rövid egy mellékszínben, amiből a másik kézben sok van.
- A többletütés abból jön, hogy a hosszú kéz aduit külön-külön lopásra használjuk.

### Példa (csak a lényeges színek)

```
              Asztal:   ♠ K Q J        ♥ A 6 5 4
              Felvevő:  ♠ A 10 9 8 7   ♥ 2
```

- **Normál játék:** a felvevő öt aduja 5 aduütés.
- **Dummy reversal:** ♥A, majd az asztal három kis kőrjét a felvevő lopja (3 lopás a hosszú kézben), aztán az asztal ♠K, ♠Q, ♠J-je kihúzza az ellenfél aduit (3-2 elosztásnál) = **6 aduütés** 5 helyett. Ehhez az asztalra többször kell belépni (pl. mellékszín-ászokkal), és a kőröket az ellenfeleknek követniük kell.

## Avoidance play

Az **„okos"** módja, hogy MINDIG ugyanazt a (veszélyes) ellenfelet tartsuk ütésen kívül. Tipikusan 3NT vagy NT-szlemnél, ahol az egyik ellenfél hosszú szín-fenyegetése aktív:

- Fineszelési irányokat választunk meg úgy, hogy a veszélyes ellenfél ne kerüljön be.
- Néha: szándékosan kiengedünk egy ütést a NEM veszélyes ellenfélnek, hogy a veszélyeshez ne kerüljön rá.
- Az impasszt úgy irányítjuk, hogy ha nem sikerül, a **nem veszélyes** ellenfél kerüljön ütésre.

### Tipikus avoidance helyzet

A felvevő 3NT-ben, Nyugat indult ♥5-vel (negyedikkel), a felvevőnek ♥Axx van. A ♥A-t **nem** vesszük be azonnal (hold-up); kelet ♥J-vel követi. Tegyük fel, kétszer hold-up-olunk, és a 3. kőr ütésénél már ♥A kötelező.

Most a felvevő tudja: **nyugat a veszélyes**, mert még 2 magas kőrje van. Bármilyen finesz, ami nyugatot beengedi, halálos. Ezért:

- Ha az asztalon ♦ A J 10 x x, a kezében ♦ x x van (hiányzik a ♦K és a ♦Q), a kezéből hív az asztal felé, és impasszol (a ♦10-zel, majd a ♦J-vel). Ha az impassz nem sikerül, **Kelet** üt — akinek a hold-up miatt már nincs kőrje. Nyugat sosem kerül ütésre.<sup>✎</sup>

## Safety play

**A maximális ütésszám helyett a SZERZŐDÉS biztosítása.** Lemondunk az „extra" ütésről egy rosszabb állásban a játékvitel garantálásáért:

### Példa: AKxxx az asztalon, belépő nélkül (4 ütésért)

Az asztalon ♣ A K x x x, a kézben ♣ x x x, és az asztalnak nincs más belépője.

- **A „mohó" játék:** ♣A, ♣K, majd a harmadik kör. 3-2 elosztásnál a harmadik kört elveszítjük, és ha a védő utána nem hív treffet, a két magas treff az asztalon ragad — csak 2 ütés.
- **Biztonsági játék:** az első kört **mindkét kézből kicsivel elengedjük**. Később a kézből kicsit hívunk az asztalhoz: ♣A, ♣K, és a két maradék treff is nyer — 3-2 elosztásnál 4 ütés, belépő nélkül is.<sup>✎</sup>
- 4-1 elosztás ellen egyik játékmód sem ad 4 ütést; a biztonsági játék a **belépő** hiányát hidalja át.

> 💡 **Általános elv:** Minden lehetséges színeloszlást vegyünk számba, és válasszuk azt a sorrendet, ami a LEGROSSZABB esetben is teljesít.

## Hold-up play (várakozás)

NT-játékban a stopperünket szándékosan visszatartjuk, hogy az ellenfél kommunikációját megszakítsuk.

**„Rule of 7":** 7 mínusz a két kezünkben lévő lapok száma az indított színben = ennyiszer engedünk át (hold-up). Pl. Axx a kézben + xx az asztalon = 5 lap → 7 − 5 = **2**: kétszer engedünk, a harmadik körben ütünk.<sup>✎</sup>

- Ha az ellenfél 5 lapos színt indít, és nálunk Axx + xx van: kétszer engedünk át, majd a 3. körben ütünk — a másik védőnek addigra elfogy ebből a színből, így ha később ő kerül ütésre, nem tudja visszahívni.
- **Veszély:** ha a hosszú színű védő később ütésre kerül, lehívja a színét → az [avoidance play](#avoidance-play)-jel kombinálva érdemes.

## Communication play (átmenetek)

A felvevő egyik fő erőforrása a két kéz közötti **„közlekedés"**. Tipikus témák:

- **Belépők megőrzése a hosszú szín lehívásához:** gyakran feláldozunk kis ütést a végén úgy, hogy a magas lapot eldobjuk a sajátunkból.
- **Unblocking:** szándékosan kidobunk egy magas lapot a rövid kézből, hogy a hosszú kéz lapja át tudjon menni.

### Klasszikus unblocking példa

```
Dummy: ♥ AKxxx
Felvevő: ♥ Q2
```

Ha a felvevő ♥Q-t és ♥2-t hagyja a végére, akkor a dummy 4. és 5. kőre nem érhető el (mert a felvevő kőr-ütései elfogytak). **Megoldás:** Mihelyt a dummyban ♥A-t és ♥K-t húzol, a kezedből **♥Q-t dobd alá** az ♥A vagy ♥K alá! Ezzel a 4. kőr nyer (♥xx), és a kommunikáció megmarad.

### Entries számolása indulás után

Mielőtt fineszelünk, mindig gondoljuk át: **hány belépőm van még a vágó-irányba?** Egy klasszikus 3NT-bukás kiváltó oka, hogy a felvevő 1 belépővel kevesebbet számol egy AQxx-finesz kétszeri ismétlésére. Pénz az életbiztosítás: 1-2 percet rászánni az átmenetek számolására *minden szerződés elején*.

## Counting – a felvevő alapdiszciplínája

Minden lejátszási taktika alapja, hogy folyamatosan számoljuk:

- **Lapok hosszát szín szerint** mindkét ellenfélnél (a kontrákból és kihagyásokból kikövetkeztetve).
- **HCP-t** a licit + a kihagyások / kontrák alapján.
- **Az ellenfelek jelzéseit** ([attitude](#attitude-upside-down), [count](#count-upside-down), [suit-preference](#suit-preference)) egész kontextusban.

Az endplay-ek és squeeze-ek 90%-ban azon múlnak, hogy a felvevő pontosan ismeri a megmaradt kártyák eloszlását az utolsó 3-4 ütés előtt.

### Mnemonika a count-hoz: „**LFP-O**"

- **L** – Licit alapján (közbeszólás → 5+ lap; passz a partnerre → max 5 HCP; stb.).
- **F** – Felüt és nem üt (ha egy ellenfél nem ad ütést egy számára nyerő lappal, az inferálható információ).
- **P** – Pakli zárt: minden szín 13 lap, az látható + asztal + általam játszott + szignálok pontosan kiadják.
- **O** – Olvasott szignálok (count + attitude, főleg az indító ütésnél).

---

<a id="gyorskereső-játék-közben"></a>
# 📋 Gyorskereső (játék közben)

> Az alábbi táblázat azt segíti, hogy menet közben gyorsan eldöntsd: **mit jelent a licit / mit kell mondanom?** Mindegyik sor linkkel mutat a részletes szabályra.

## Indulóként – Első licit

| Lapom | Licit | Hivatkozás |
| :---- | :---- | :---- |
| 15–17 HCP, balanced (4-3-3-3 / 4-4-3-2 / 5-3-3-2, 5-ös nemessel is) | **1NT** | [Induló licitek](#induló-licitek--részletes-táblázat) |
| 20–21 HCP, balanced | **2NT (Stop)** | [Induló licitek](#induló-licitek--részletes-táblázat) |
| 25–27 HCP, balanced<sup>✎</sup> | **3NT (Stop)** | [Induló licitek](#induló-licitek--részletes-táblázat) |
| 22–24 HCP, balanced<sup>✎</sup> | **2♣** → válasz → **2NT** | [2♣ + rebid](#egyéb-megfontolások-az-erős-2-treff-után) |
| 22+ HCP balanced, *vagy* 19+ HCP + 9+ playing trick (eloszlásos) | **2♣ (Stop!)** | [Erős 2 treff](#erős-2-treff-indulás) |
| 12+ HCP + 5-ös nemes | **1♥** vagy **1♠** | [Általános irányelvek](#általános-irányelvek) |
| 12+ HCP, nincs 5-ös nemes, 4+ káró | **1♦** | [Általános irányelvek](#általános-irányelvek) |
| 12+ HCP, nincs 5-ös nemes, 3-3 nemnemes | **1♣** (convenient minor) | [Általános irányelvek](#általános-irányelvek) |
| Rule of 20 igazolja (≥ 20), 10–11 HCP, hosszú szín | **1 szín** (légy bátor!) | [Rule of 20](#the-rule-of-20) |
| 6–10 HCP (kedvezőben 5–10), 6-os szín, nincs „2 bare ace", a Rule of 20 nem teljesül<sup>✎</sup> | **Stop 2♦/♥/♠** | [Gyenge 2-es](#induló-licitek--részletes-táblázat) |
| 6–10 HCP, 7-os szín, 2+ honor<sup>✎</sup> | **Stop 3♣/♦/♥/♠** | [Gyenge 3-as](#induló-licitek--részletes-táblázat) |
| 3. kézben: 10–11 HCP, jó 5-ös szín | **1 szín** (könnyített nyitás)<sup>✎</sup> | [Első licit](#első-licit) |
| 4. kézben: HCP + pikkek száma ≥ 15 (Rule of 15) | **1 szín**, különben passz<sup>✎</sup> | [Első licit](#első-licit) |
| Nincs Rule of 20, nincs hosszú szín | **PASSZ** | — |

## Segítőként – Partner 1-szintű színes nyitására (közbeszólás nélkül)

| Lapom partner 1♥ / 1♠ nyitására | Licit | Hivatkozás |
| :---- | :---- | :---- |
| 6–9 HCP, 3+ adu (nem 4!) | **2 ugyanaz a szín** | [A) Első válasz](#áttekintő-táblázat) |
| 6–9 HCP, **4 lapos** fit | **3♣** (Bergen mass) | [Bergen Raises](#bergen-raises) |
| 10–12 HCP, **4 lapos** fit | **3♦** (Bergen mass) | [Bergen Raises](#bergen-raises) |
| 0–5 HCP, 4 lapos adu (preempt) | **3 ugyanaz** | [Bergen Raises](#bergen-raises) |
| 10–12 HCP, 3 lapos fit | **1NT**, majd ugrás 3 ugyanazra<sup>✎</sup> | [A) Első válasz](#áttekintő-táblázat) |
| 0–9 HCP, 5+ adu, eloszlásos | **4 ugyanaz** (preempt)<sup>✎</sup> | [A) Első válasz](#áttekintő-táblázat) |
| 13+ HCP, 4+ lapos fit, slem-érdeklődés | **2NT** (Jacoby 2NT) | [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra) |
| 6–16 HCP, 4+ pikk, partner kőrt nyitott<sup>✎</sup> | **1♠** (új szín, forcing) | [A) Első válasz](#áttekintő-táblázat) |
| 12–15 HCP, egyke/void + 4+ fit<sup>✎</sup> | **Splinter** (dupla ugrás új színben) | [Splinter](#splinter-bids) |
| 6–12 HCP, nincs fit, nincs új színem | **1NT** (semi-forcing) | [Semi-forcing 1NT](#semi-forcing-1nt-1m--1nt) |
| Új szín, 2-es szinten, 13+ HCP (1♠ után a 2♥: 5+ kőr) | **2♣ / 2♦ / 2♥** (2/1 GF) | [2/1 Game Forcing](#21-game-forcing-és-reverse-bidding) |
| **Passzolt segítőként**, 10–11 HCP, 3+ adu | **2♣** (Reverse Drury) | [Drury](#drury-konvenció-passzolt-segítő) |

## Segítőként – Partner 1♣ / 1♦ nyitására (közbeszólás nélkül)

| Lapom | Licit | Hivatkozás |
| :---- | :---- | :---- |
| 6+ HCP + 4+ nemes | **1♥ / 1♠** | [Inverted minor jegyzet](#inverted-minor-csak-nem-nemes-nyitásra) |
| 10+ HCP, 4+ fit, nincs nemes | **2 ugyanaz** (Inverted minor, erős) | [Inverted minor](#inverted-minor-csak-nem-nemes-nyitásra) |
| 0–6 HCP, 5+ fit, nincs nemes | **3 ugyanaz** (Inverted minor, gyenge) | [Inverted minor](#inverted-minor-csak-nem-nemes-nyitásra) |
| 7–9 HCP, alsó fit, nincs nemes | **1NT**<sup>✎</sup> | [Inverted minor](#inverted-minor-csak-nem-nemes-nyitásra) |
| 11–12 HCP balanced / 13–15 HCP balanced, nincs nemes | **2NT** / **3NT**<sup>✎</sup> | [Inverted minor](#inverted-minor-csak-nem-nemes-nyitásra) |
| 17+ HCP, 4+ új szín | **Jump-shift** | [A) Első válasz](#áttekintő-táblázat) |

## Segítőként – Partner 1NT nyitására (közbeszólás nélkül)

| Lapom | Licit | Hivatkozás |
| :---- | :---- | :---- |
| 0–7, nincs 5-ös nemes, nincs 6-os alsó | **PASSZ** | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| 8+ HCP, legalább egy 4-es nemes<sup>✎</sup> | **2♣** (Stayman) | [Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2) |
| 0–7 HCP, 4-4-4-1 vagy hasonló rövid treffel | **2♣** (Garbage Stayman), a partner bármelyik válaszát passzolod<sup>✎</sup> | [Garbage Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2) |
| 0–7 HCP, mindkét nemesből 4+<sup>✎</sup> | **2♣**, majd 2♦ után **2♥** (Crawling: a partner passzol vagy 2♠-re javít) | [Crawling Stayman](#crawling-creeping-stayman-konvenció) |
| 10+ HCP, 5-4 nemes | **2♣** → ha 2♦, akkor **3♥/♠** (Smolen) | [Smolen](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2) |
| 5+ kőr, bármilyen erő<sup>✎</sup> | **2♦** (Jacoby transfer) | [Jacoby transzfer](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre) |
| 5+ pikk, bármilyen erő<sup>✎</sup> | **2♥** (Jacoby transfer) | [Jacoby transzfer](#jacoby-transzfer-i-és-ii-1nt--2-kőrre-1nt--2-pikkre) |
| 6+ alsó szín, bármilyen erő (gyengével menekülés)<sup>✎</sup> | **2♠** (minor transfer) | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| 8–9 HCP, balanced | **2NT** | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| 10–15 HCP, balanced, nincs 4-es nemes | **3NT**<sup>✎</sup> | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| 6+ káró, jó szín, invit | **3♦**<sup>✎</sup> | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| 6+ nemes, slem-érdeklődés | **3♥ / 3♠**<sup>✎</sup> | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| 10+ HCP, nincs 4-es nemes, van 3-as nemes<sup>✎</sup> | **3♣** (Puppet Stayman) | [Puppet Stayman](#puppet-stayman-konvenció-1nt--3-vagy-2nt--3) |
| 16–17 HCP, balanced, slem-meghívás | **4NT** (kvantitatív, NEM ászkérdés!) | [A) Segítő válaszai](#a-segítő-válaszai-1nt-indulásra-közbeszólás-nélkül) |
| Ászkérdés (slem-kontextus) | **4♣** (Gerber!) | [Gerber](#gerber-szanra-adott-ász--és-királykérdés) |

## Segítőként – Partner 1♥/1♠ nyitására, ellenfél X-elt (takeout double)

| Lapom | Licit | Hivatkozás |
| :---- | :---- | :---- |
| 0–5 HCP, nincs jó licit | **PASSZ** | — |
| 6–9 HCP, 3+ adu | **2 ugyanaz a szín** (konstruktív) | [Ellenfél kontrázott — közbeszólás](#ellenfél-kontrázott--ez-is-közbeszólás) |
| **10+ HCP, 4+ adu** | **2NT (Jordan)**, limit vagy erősebb<sup>✎</sup> | [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) |
| 0–6 HCP, 4+ adu, preempt | **3 ugyanaz a szín** | [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) |
| 0–7 HCP, 5+ adu, shape-es | **4 ugyanaz a szín** | [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) |
| 10+ HCP, **nincs** 4+ adu | **XX (rekontra)** | [Rekontra](#rekontra-erős) |
| 12–15 HCP, 4+ adu + egyke/void<sup>✎</sup> | **Dupla ugrás új színben** (splinter) | [Splinter](#splinter-bids) |
| 6–9 HCP, saját szín<sup>✎</sup> | **Új szín** (NF; 2-es szinten 5+ lap) | [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) |
| 6–9 HCP, balanced, nincs fit<sup>✎</sup> | **1NT** | [Jordan 2NT](#jordan-2nt-4-fit--10-hcp-take-out-double-után) |

<a id="gyors-advancer"></a>
## Partner overcallozott – mit mondok? (pl. (1♦) – 1♠ – (P) – ?)

| Lapom | Licit | Hivatkozás |
| :---- | :---- | :---- |
| 0–5 HCP, nincs fit | **PASSZ** | [Advancer](#advancer) |
| 6–9 HCP, 3+ adu | **2♠** (sima emelés) | [Advancer](#advancer) |
| 10+ HCP, 3+ adu (vagy bármilyen erős kéz) | **2♦** (cuebid) | [Advancer](#advancer) |
| 0–6 HCP, 4+ adu | **3♠** (preempt) | [Advancer](#advancer) |
| 8–12 HCP, saját 5+ lapos szín | **Új szín** (NF) | [Advancer](#advancer) |
| 8–10 / 11–12 / 13+ HCP, balanced, fogás | **1NT / 2NT / 3NT** | [Advancer](#advancer) |

## Ellenfél közbeszólt – mit jelent a kontrám?

| Szekvencia | Kontra jelentése | Hivatkozás |
| :---- | :---- | :---- |
| Mi nyitottunk → ellenfél közbeszólt → partner kontra | **Negatív double**, 6+ HCP, pontosan 4 lapos nem-közbeszólt nemes | [Negatív kontra](#negatív-kontra-a-standard-sayc-b-konvenció) |
| Mi nyitottunk (bármit) → partner 1-es szinten új színt válaszolt → ellenfél közbeszólt (legfeljebb a partner színének 2-es szintjéig) → mi kontra<sup>✎</sup> | **Support Double**, pontosan 3 lapos partner-fit | [Support Double](#support-double) |
| Ellenfél nyitott → kontra (közvetlen) | **Take-out double**, 12–15 HCP | [Take-out Double](#take-out-double) |
| Ellenfél nyitott → passz → passz → kontra | **Reopening double**, 8–14 HCP, rövidség | [Reopening Double](#újranyitó-kontra-reopening-double) |
| Mi nyitottunk → ellenfél kontra → mi rekontra | **Erős rekontra**, 10+ HCP, nincs fit | [Rekontra](#rekontra-erős) |
| Ellenfél nyitott → kontra → partner válaszolt → én új színt / NT-t / emelést mondok | Az első kontra **Power double** volt, 16+ HCP<sup>✎</sup> | [Power Double](#power-double-erős-kontra-16-hcp) |
| 1NT-re ellenfél 2♣-vel szólt közbe → mi kontra / 2♦, 2♥, 2♠ után kontra | **Stayman** / **büntető** (Lebensohl)<sup>✎</sup> | [B) Válaszok 1NT-re](#az-ellenfél-kettes-szinten-szólt-közbe--kontra) |
| Ellenfél ászkérdésünkbe közbeszólt → kontra | **Páros** számú kulcslap (DEPO)<sup>✎</sup> | [DEPO](#ha-közbeszóltak-az-ászkérdésre--depo) |
| Partner kontrázott / overcallozott → az ellenfél emelt → kontra | **Responsive**, 8+ HCP, a be nem mondott színek<sup>✎</sup> | [Kontra – általános szabály](#kontra-altalanos-szabaly) |
| Ellenfél mesterséges licitje (Stayman, transzfer, cuebid…) → kontra | **Indulásjelző**: ezt a színt hívd<sup>✎</sup> | [Kontra – általános szabály](#kontra-altalanos-szabaly) |
| Saját 1NT-nket kontrázták → rekontra | **Büntető**, 9+ HCP<sup>✎</sup> | [1NT kontra után](#1nt-kontra-utan) |

## Slamkereső szekvenciák – gyorsmenü

| Helyzet | Licit | Hivatkozás |
| :---- | :---- | :---- |
| Adu megegyezve (♠), kulcslapokat kérdezek | **4NT** (Kickback) | [Kickback 1430](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) |
| Adu megegyezve (♥), kulcslapokat kérdezek | **4♠** (Kickback) | [Kickback 1430](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) |
| Adu megegyezve (♦), kulcslapokat kérdezek | **4♥** (Kickback) | [Kickback 1430](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) |
| Adu megegyezve (♣), kulcslapokat kérdezek | **4♦** (Kickback) | [Kickback 1430](#kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430) |
| NT nyitás után, slem-kontextus, ász kell | **4♣** (Gerber) | [Gerber](#gerber-szanra-adott-ász--és-királykérdés) |
| Adu OK, kulcslapok OK, király is kell | **5NT** (Specific King Ask) | [5NT](#5nt-specific-king-ask-királykérdés-kickback-után) |
| Adu OK, void van mellékszínben | **5 új szín** (Exclusion) | [Exclusion](#exclusion-blackwood) |
| Adu OK, kontroll-mutogatás | **A Kickback-licit alatti 4-es szintű színek** (Cuebid); a Kickback-szín kontrollja = **4NT**<sup>✎</sup> | [Cuebid](#cuebid--első--és-másodkörös-kontrollok) |

## Védekezés – jelzések

| Jelzés helyzete | Konvenció | Jelentés (upside-down) |
| :---- | :---- | :---- |
| Partner indított | **Attitude** | Kicsi = bátorítás, nagy = elbátortalanítás |
| 2. menet, követni kell | **Count** | Kicsi = páros, nagy = páratlan |
| Színváltást kell sugallnom | **Suit-preference** | Kicsi = olcsóbb szín, nagy = drágább szín |
| Nem tudok színt adni (első dobás) | **Attitude dobás** | Kicsi = ezt kérem, nagy = ezt nem kérem<sup>✎</sup> |
| Indulás | **4. legjobb / sorozat teteje / AK-ból ász** | Részletesen: [Indulókártya](#indulokartya)<sup>✎</sup> |

---

## Példa licitsorozatok minden főbb konvencióhoz

> 💡 Minden példában a Nyitó balra, a Segítő jobbra van — a sorrend a nemzetközi licitlap szerinti olvasási irány.

### Stayman + 4-3 nemes felderítés

| Nyitó (15–17 NT) | Segítő (10 HCP, 4-3-3-3, 4 kőr) |
| :---- | :---- |
| 1NT | 2♣ (Stayman) |
| 2♥ („van 4 kőröm") | 4♥ (megvan a fit, 15–17 + 10 = 25–27 pont) |

### Jacoby transfer + szuper-elfogadás

| Nyitó (17 NT, 4 pikk) | Segítő (10, 5 pikk) |
| :---- | :---- |
| 1NT | 2♥ (Jacoby transfer pikkre) |
| **3♠** (szuper-elfogadás: 4 pikk + 16–17 HCP) | 4♠ (van fit + jó pont, megyünk gémre) |

### Negative double + folytatás

| Nyitó (1♦) | Ellenfél (1♥) | Segítő (4 pikk, 11 HCP) | Ellenfél (passz) |
| :---- | :---- | :---- | :---- |
| 1♦ | 1♥ | **X** (negative: 4 pikk + 6+ HCP) | Passz |
| 1♠ (4 pikkem van) | passz | 3♠ (10–12 limit) | passz |
| 4♠ (van pont rá) | | | |

### Splinter + Kickback slem

| Nyitó (♠ Kx, ♥ AJTxxx, ♦ KQx, ♣ xx) | Segítő (♠ Axx, ♥ KQxx, ♦ Axxxx, ♣ x) |
| :---- | :---- |
| 1♥ | **4♣** (Splinter: 4+ kőr, 12–15 HCP, ♣ egyke vagy void) |
| **4♠** (Kickback: ♥ az adu, hány kulcslapod van?) | 5♣ (2. lépcső: 0 vagy 3 kulcslap — itt 3: ♠A, ♦A, ♥K) |
| 6♥ (4 kulcslap megvan, a ♣A hiányzik → kis slem) | passz |

### Lebensohl 1NT ellen + különböző folytatások

**Gyenge kéz (5 HCP, ♦ QJxxxx):**

| Nyitó | Ellenfél | Segítő | |
| :---- | :---- | :---- | :---- |
| 1NT | 2♥ (overcall) | **2NT** (Lebensohl) | |
| 3♣ (kötelezően) | passz | 3♦ (lezáró: gyenge, a kőrnél alacsonyabb szín) | |

**Game force (12 HCP, ♠ AQxx, kőr stopper nélkül):**

| Nyitó | Ellenfél | Segítő | |
| :---- | :---- | :---- | :---- |
| 1NT | 2♥ | **3♥** (közvetlen cuebid: Stayman, 4 pikk, NINCS kőr stopper) | |
| 3♠ („van 4 pikkem") | | 4♠ (game!) | |

**Game force (12 HCP, ♠ KQJxx):**

| Nyitó | Ellenfél | Segítő | |
| :---- | :---- | :---- | :---- |
| 1NT | 2♥ | **3♠** (közvetlen: 5+ pikk, GF) | |
| 4♠ (3+ pikk, megvan a fit) | | | |

### 2/1 Game Forcing + lassú szerkezet-feltárás

| Nyitó (♠ AKxxx, ♥ Kx, ♦ AJxx, ♣ xx) | Segítő (♠ xx, ♥ Axxx, ♦ Kxx, ♣ AKxx) |
| :---- | :---- |
| 1♠ | 2♣ (2/1 GF — már gémig megyünk) |
| 2♦ (4 káró, kényelmesen) | 2♥ (4 lapos kőr) |
| 2NT (nincs kőr fit, a kőrben Kx fogás; a 2/1 után a 2NT nem korlátoz) | 3NT (lezáró, megvan a 3NT-pont) |

### Bergen mass-emelés példa

| Nyitó (♠ Kxxx, ♥ AQxxx, ♦ Ax, ♣ Kx) | Segítő (♠ xx, ♥ Kxxx, ♦ KQxx, ♣ Axx) |
| :---- | :---- |
| 1♥ | **3♦** (Bergen: 4 lap kőr, 10–12 HCP) |
| 4♥ (megvan a 9 adu + pontok) | passz |

---

## Gyakori licitálási hibák – anti-pattern szekció

> ⚠️ Az alábbi „gyakori csapdákat" érdemes ismerni és aktívan kerülni.

### 1. Stayman 4 lapos major trumf nélkül

**Hiba:** 1NT → 2♣ ÉS nincs 4 lapos kőr/pikk a segítőnél.

A Stayman **kizárólag** akkor jó, ha a segítőnek van legalább egy 4-es nemese, vagy [Garbage Stayman](#stayman-smolen-és-garbage-stayman-konvenciók-1nt--2) helyzet áll fenn (gyenge kéz, rövid treff). Nem szabad „csak úgy, kíváncsiságból" Staymant licitálni.

### 2. Túl erős nemes-emelés gyenge kerettel

**Hiba:** 1♥ → 3♥, amikor a segítőnek 11 HCP-je és 3 lapos kőre van.

A 3♥ a Bergen rendszerben **preempt** (0–5 HCP, 4 lapos adu), nem invitáló. Helyette: 3 lapos fittel és 10–12 ponttal előbb [1NT (semi-forcing)](#semi-forcing-1nt-1m--1nt), majd ugrás 3♥-re (3 lapos limit emelés). 4 lapos fittel [Bergen 3♦](#bergen-raises), 13+ ponttal és 4 lapos fittel [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra).<sup>✎</sup>

### 3. Fourth-suit forcing helyett természetes 4. szín

**Hiba:** 1♣ – 1♥ – 1♠ – **2♦** azzal a szándékkal, hogy *valódi* káró-színt mutass.

Ez **forcing**! Ha valódi káród van és sign-off-ot akarsz, először Stayman-szerű licitálás, vagy NT-re emelés érdemes. A 4. szín = „mondj még valamit, nem értek egyet a NT-vel".

### 4. Splinter ász-szingli/színhiány esetén

**Hiba:** 1♥ → 4♦, amikor a segítőnél ♦A egyedül van (és 4 kőre + 13 HCP-je).

A splinter „extra rövid színt" jelez (a 0–1 hossz „bónusz", mert nyitónak nem kell káró-üt elvesztenie). Ha az egyetlen káró épp az ász, akkor **nem nyertünk semmit** — ezt a felvevő nem tudja kihasználni (az ász akkor is ütött volna). Helyette: használj [Jacoby 2NT](#jacoby-2nt-segítőként-csak-nemes-nyitásra)-t.

### 5. 1NT-re 4NT-vel ászkérdést indítani

**Hiba:** 1NT → 4NT → Te elkezded számolni az ászokat.

A 4NT itt **kvantitatív** (16–17 HCP)! Ászkérdéshez **Gerber (4♣)**! Lásd: [Gerber](#gerber-szanra-adott-ász--és-királykérdés).

### 6. Gyenge 2-es Rule of 20-as kézzel

**Hiba:** 11 HCP + 6 ♠ + 3 ♣ → 11+6+3=20 → indítasz **2♠**-t.

**Helyette:** **1♠**! A Rule of 20-as kézzel az 1-szintű nyitás magasabb értékű — több licit-rugalmasság, magasabb pontosság, esetleg gém. A gyenge 2-es csak **gyenge** kézhez való.

### 7. Reverse hiányában elveszett 17 HCP

**Hiba:** 17 HCP + 5 treff + 4 káró → 1♣ → 1♠ → **2♣** (helyett 2♦ reverse).

A 2♣ rebid 12–16 HCP-t mutat — a partner most már soha nem fog tudni a 17-edik pontról. Ha 17+ van, **kötelező** reverse-elni (2♦) vagy 2NT ugorni (18–19 balanced).

---

## TODO – kidolgozandó és olvasnivalók

Az alábbi témák további elmélyítése javasolt; a hivatkozott források mindegyikét érdemes legalább egyszer átfutni.

### Alapok és értékelés

- Hand evaluation (length points, evaluation alapok): [en.wikipedia.org/wiki/Hand_evaluation](https://en.wikipedia.org/wiki/Hand_evaluation)
- Zar Petkov rendszere (Zar Points eredeti cikkek): keresett Bridge Bulletin archívum

### Lebensohl és kapcsolódó konvenciók

- Weak twos and Lebensohl: [sydneybridgecentre.com/wp/weak-twos-and-lebensohl/](https://sydneybridgecentre.com/wp/weak-twos-and-lebensohl/)
- Lebensohl over Weak Two: [bridgebum.com/lebensohl_over_weak_two.php](https://www.bridgebum.com/lebensohl_over_weak_two.php)
- Lebensohl after 1NT: [bridgebum.com/lebensohl_after_1nt.php](https://www.bridgebum.com/lebensohl_after_1nt.php)

### Felvevő technikák (declarer play)

- Trump coup és coup család (kiváló kiindulás): [mapiano.com/coup.htm](https://www.mapiano.com/coup.htm)
- Kelsey: *Squeeze Play in Bridge*
- Kelsey & Ottlik: *Adventures in Card Play* – haladó squeeze és coup
- Reese: *The Expert Game* – inferencia és counting

### További olvasnivalók

- WNT konvenciók: [bridgewinners.com/article/view/5431-convention-after-wnt/](https://bridgewinners.com/article/view/5431-convention-after-wnt/)
- Andrew Robson – Tips for Intermediates: [andrewrobson.co.uk/article/tips_for_intermediates/2783](https://www.andrewrobson.co.uk/article/tips_for_intermediates/2783)

### Cue bidek és slem-keresés

- Splinters (részletesen): [bridgebum.com/splinters.php](https://www.bridgebum.com/splinters.php)
- Slam-seeking conventions: [en.wikipedia.org/wiki/Slam-seeking_conventions](https://en.wikipedia.org/wiki/Slam-seeking_conventions)

### BBO referencia (AdvGIB 2/1)

- GIB system notes: [bridgebase.com/doc/gib_system_notes.php](https://www.bridgebase.com/doc/gib_system_notes.php)

### Még kidolgozandó témák a következő iterációhoz

- További squeeze családok: backwash squeeze, ekvivalens-stripping, suicide squeeze
- Defenzív coup-ok: Merrimac coup, Deschapelles coup, Crocodile coup
- Kvantitatív 4NT további szekvenciák (slem-tapogatózás után)
