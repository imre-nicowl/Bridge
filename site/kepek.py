"""A Pics/ képek tartalma táblázatként (markdown), magyarul.

A README a képeket ``![...](Pics/<név>.png)`` sorral hivatkozza; a generátor ezek
helyére az itteni táblázatot teszi. A README-ben nem hivatkozott képek a honlap
végén, a „Függelék” fejezetben jelennek meg. Ha egy kép eltér a szabályzat
szövegétől, a szöveg az irányadó: az eltérést a ``megjegyzes`` mezőben jelezzük.
"""

# Képek, amelyeket a README hivatkoz: a kép helyére kerülnek.
INLINE = {
    "strong_clubs_raise_responses": {
        "cim": "Az induló viszontválaszai 1♣ → 2♣ után",
        "md": """
| Viszontválasz | Jelentés |
| :---- | :---- |
| 2♦ | Természetes, 4+ káró. Kiegyensúlyozatlan kezet mutat (kiegyensúlyozott kézzel a nyitó szant licitálna). Forcing. |
| 2♥ / 2♠ | Természetes, 3+ lap. Van, aki csak stoppert mutató licitként játssza. Forcing. |
| 2NT | Kiegyensúlyozott, 12–14 HCP. Nem forcing. |
| 3♣ | Természetes, 5+ treff. Nem forcing. |
| 3♦ | Természetes, minimum, 4+ káró. Forcing. |
| 3NT | Kiegyensúlyozott, 18–19 HCP. |
""",
    },
    "strong_diamonds_raise_responses": {
        "cim": "Az induló viszontválaszai 1♦ → 2♦ után",
        "md": """
| Viszontválasz | Jelentés |
| :---- | :---- |
| 2♥ / 2♠ | Természetes, 3+ lap. Van, aki csak stoppert mutató licitként játssza. Forcing. |
| 2NT | Kiegyensúlyozott, 12–14 HCP. Nem forcing. |
| 3♣ | Természetes, 4+ treff. Valószínűleg kiegyensúlyozatlan kéz. Forcing. |
| 3♦ | Természetes, minimum, 5+ káró. Nem forcing. |
| 3NT | Kiegyensúlyozott, 18–19 HCP. |
""",
    },
    "void_RKCB": {
        "cim": "Void-válaszok az 1430 ászkérdésre",
        "md": """
| A segítő licitje | Jelentés |
| :---- | :---- |
| 5NT | Páros számú kulcslap, és valahol egy színhiány. |
| 6♣ | Páratlan számú kulcslap, és:<br>• treff-void, ha nem treff az adu, vagy<br>• void bármely más színben, ha treff az adu. |
| 6♦ | Páratlan számú kulcslap, és:<br>• káró-void, ha kőr vagy pikk az adu, vagy<br>• kőr- vagy pikk-void, ha káró az adu. |
| 6♥ | Páratlan számú kulcslap, és:<br>• kőr-void, ha pikk az adu, vagy<br>• pikk-void, ha kőr az adu. |
""",
        "forras": "Az eredeti (angol) ábra a 4NT-vel kérdezett RKC 1430-ra készült.",
    },
}

# Képek, amelyeket a README nem hivatkoz: a Függelékbe kerülnek.
# "hol": a szöveg megfelelő helye (horgony a honlapon).
FUGGELEK = {
    "weak2_responses_range": {
        "cim": "Válaszok a gyenge 2-esre – pontsávok",
        "hol": ("a-válaszok-közbeszólás-nélkül", "Válasz a gyenge 2-esre"),
        "html": "SAVOK",  # külön rajzolja a build.py (sávos táblázat)
        "inline_utan": "a-válaszok-közbeszólás-nélkül",
    },
    "1430_table": {
        "cim": "1430 válaszok (4NT-kérdésre)",
        "hol": ("kickback-helyett-4nt-kickback-roman-key-card-blackwood-rkc-ászkérdés--1430", "Kickback – 1430"),
        "md": """
| A segítő licitje | Jelentés |
| :---- | :---- |
| 5♣ | 1 vagy 4 kulcslap. |
| 5♦ | 0 vagy 3 kulcslap. |
| 5♥ | 2 vagy 5 kulcslap, adu dáma nélkül. |
| 5♠ | 2 vagy 5 kulcslap, adu dámával. |

A 4NT-t licitáló általában (!) ki tudja következtetni, hogy 0/3, 1/4 vagy 2/5 kulcslapról van szó.
""",
        "megjegyzes": "Az ábra a hagyományos 4NT-kérdésre szól. Mi Kickbacket játszunk: ugyanez a sorrend, de a kérdő licittől számolt lépcsőkben (1.–4. lépcső).",
    },
    "OGUST_responses": {
        "cim": "Ogust válaszok (gyenge 2-es → 2NT → ?)",
        "hol": ("ogust--válaszok-az-induló-kérdésére-2--2nt--", "OGUST"),
        "md": """
| Licit | Jelentés |
| :---- | :---- |
| 3♣ | Gyenge kéz (5–7 pont), csak egy a top 3 honor közül a preempt-színben. |
| 3♦ | Gyenge kéz (5–7 pont), kettő a top 3 honor közül. |
| 3♥ | Jó kéz (8–10 pont), egy a top 3 honor közül. |
| 3♠ | Jó kéz (8–10 pont), kettő a top 3 honor közül. |
| 3NT | Jó kéz (8–10 pont), mindhárom top honor. |
""",
    },
    "exclusion_RKCB": {
        "cim": "Exclusion Blackwood (az eredeti ábra)",
        "hol": ("exclusion-blackwood", "Exclusion Blackwood"),
        "md": """
Megegyezett adu után egy másik színben a 4-es vagy 5-ös szintre ugrás jelentése: *„Partner, ebben a színben színhiányom van. Érdekel a slem, és nem számít, nálad van-e ennek a színnek az ásza. Mondd meg, hány kulcslapod van, ezt az ászt nem számítva.”*

| Nyitó | Segítő |
| :---- | :---- |
| 1♥ | 3♥ |
| **4♠** | |

Itt a 4♠ pikk-voidot mutat, és a pikk ász nélkül kérdezi a kulcslapokat.
""",
        "megjegyzes": "A szabályzat szövege az irányadó: nálunk csak az **5-ös szintű** ugrás Exclusion. A példa nálunk nem érvényes: az 1♥ → 3♥ preemptív emelés (0–5 pont), kőr adunál pedig a 4♠ a Kickback-kérdés.",
    },
    "strong_minor_raise": {
        "cim": "Erős és gyenge alsószín-emelés (inverted minor)",
        "hol": ("inverted-minor-csak-nem-nemes-nyitásra", "Inverted minor"),
        "md": """
| | Erős emelés<br>1♣ → 2♣, 1♦ → 2♦ | Gyenge ugró emelés<br>1♣ → 3♣, 1♦ → 3♦ |
| :---- | :---- | :---- |
| Pont | 10+ | 0–6 |
| Támogatás | legalább 4 lap | legalább 5 lap |
| 4 lapos nemes | nincs | nincs |
| Forcing? | egy körig forcing | – |
""",
        "kepek": ["strong_minor_raise", "weak_minor_raise"],
    },
}
