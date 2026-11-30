# Taste My Personality — David · Red Edition

![Náhled stránky](screenshot.jpg)

**Živá stránka:** (https://kyseladavid47-lang.github.io/taste-my-personality/)

Minimalistická produktová stránka limitované edice plechovky. Školní projekt.

## Koncept

Bílé pozadí, jedna červená plechovka a nic navíc. Méně prvků, víc prostoru.

- **Název edice:** Red Edition Nº 01
- **Slogan:** „Keep It Simple“
- **Plechovka:** klasická červená, jméno *David* ve skriptovém písmu s vlastním švihem pod ním,
  bílá vlna přes plechovku, na zadní straně svislý nápis KEEP IT SIMPLE

## Grafické prvky

| Prvek | Význam |
| --- | --- |
| Červená plechovka | hlavní a dominantní prvek stránky |
| Tenká červená vlna přes celou stránku | navazuje na bílou vlnu na plechovce, postupně se vykreslí |
| Bublinky | stoupají kolem plechovky jako v čerstvě otevřeném nápoji |
| Velký nadpis za plechovkou | překrývání objektů, vizuální hierarchie |

## Barevná paleta

| Název | Hex |
| --- | --- |
| White | `#FFFFFF` |
| Red | `#E4002B` |
| Black | `#111111` |
| Grey | `#EDEDED` |

## Animace a interakce

- plechovka se sama otáčí a levituje
- najetí myší: plechovka se zvedne a zrychlí rotaci
- tažení do stran: ruční otáčení se setrvačností (funguje i na mobilu), kliknutí ji roztočí
- pohyb myši: jemný parallax nadpisu, vlny a bublin
- vlna se při načtení vykreslí, bublinky stoupají
- respektuje `prefers-reduced-motion`, šipkami ←/→ lze plechovku otáčet z klávesnice

## Technické řešení

- čisté HTML, CSS a JavaScript bez knihoven
- plechovka: etiketa jako opakovaný background přes fotku prázdné plechovky,
  `background-blend-mode: multiply` + `mask-image` ve tvaru plechovky, světla přes pseudo-elementy
- vrstvení přes `position: absolute` a `z-index`, nadpis leží za plechovkou
- responzivní pro počítač, tablet i mobil
- vlastní favicon a titulek stránky

## Struktura projektu

```
taste-my-personality/
├── index.html
├── css/style.css
├── js/main.js
├── images/          # etiketa, plechovka, favicon
├── fonts/           # Anton, DM Sans (+ licence OFL)
├── src/             # zdroj etikety: build_label.py → label.svg
├── screenshot.jpg
└── README.md
```

## Zdroje

- Fotka prázdné plechovky (`images/can-mockup.png`, zmenšená): ukázkový projekt
  „Coca-Cola 3D Rotation“ od Umesh Joshi (Ralph), dodaný k zadání
- Etiketa a favicon: vlastní vektorová grafika, etiketa generovaná skriptem `src/build_label.py`
- Písma (SIL Open Font License): [Anton](https://fonts.google.com/specimen/Anton),
  [DM Sans](https://fonts.google.com/specimen/DM+Sans); písmo jména na etiketě: TeX Gyre Chorus (GUST Font License)
- Při tvorbě jsem využil AI asistenta (Claude) na návrh a kód.

*Školní projekt. Není spojen se společností The Coca-Cola Company.*
