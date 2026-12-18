# A honlap generátora

A `docs/index.html` a tároló gyökerében lévő `README.md`-ből készül. **Ne szerkeszd kézzel**: a README
módosítása után futtasd újra a generátort, és commitold a `docs/` mappát is.

```bash
pip install markdown-it-py   # egyszer
python3 -B site/build.py
```

A generátor ellenőrzi a belső linkeket; ha egy `#horgony` nem létezik, kiírja, és hibakóddal lép ki.

| Fájl | Mi van benne |
| :---- | :---- |
| `build.py` | README → HTML: fejezetek, horgonyok (GitHub-stílusú), színjelek, ✎ jelek, ellenőrzés |
| `kepek.py` | A `Pics/` képek tartalma táblázatként (a README-ben hivatkozottak a kép helyére kerülnek, a többi a Függelékbe) |
| `template.html`, `style.css`, `app.js` | Az oldal váza, stílusa és működése (keresés, összecsukás, gyors navigáció) |

A kimenet egyetlen önálló fájl: internet nélkül, dupla kattintással is megnyitható, és GitHub Pages-en a
`docs/` mappából kiszolgálható (Settings → Pages → Branch: `main`, mappa: `/docs`).
