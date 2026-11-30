---
name: inspira-ui
description: Usare per scegliere, installare e adattare componenti Inspira UI (Vue/Nuxt, porting di Magic UI e Aceternity) nel sito PCC 2027, fase 3 (design e scroll) e fase 4 (build Nuxt). Copre scelta del componente, dipendenze, copia del sorgente da commit fissato, e i controlli obbligatori su reduced-motion, contrasto, peso e richieste esterne. Non per React/Next.js (lì c'è magic-ui).
license: MIT (Inspira UI, rahulv.dev)
metadata:
  upstream: https://github.com/unovue/inspira-ui
  pinned-commit: eec920b
---

# Inspira UI nel sito PCC 2027

Inspira UI non è un pacchetto: è un catalogo di 155 componenti Vue che si copiano nel progetto (shadcn-style). Stack richiesto: Nuxt, Tailwind v4, `motion-v`, `@vueuse/core`, `tw-animate-css`, `@inspira-ui/plugins`. Alcuni componenti vogliono anche `three`, `ogl`, `gsap`, `cobe`.

## File di questa skill
- `references/indice.md`: i componenti per categoria (backgrounds, buttons, cards, cursors, text-animations, special-effects, visualization, miscellaneous, testimonials, input-and-forms, device-mocks, html-in-canvas).
- `references/components/<categoria>/<nome>.md`: prop e API di ogni componente. La pagina non contiene il codice.
- `references/installation.md`: setup Tailwind, dipendenze, variabili CSS del tema.

## Come si usa
1. Parti dall'effetto che serve alla sezione (scheda di fase 3), non dal catalogo. Una sezione, un effetto: mai due effetti ad alto movimento nella stessa schermata.
2. Cerca il componente in `references/indice.md` e leggi il suo file in `references/components/`.
3. Il codice sta nel repo `unovue/inspira-ui`, cartella `app/components/inspira/ui/<nome>/`. Copia i file da quel percorso **al commit `eec920b`**, non dal ramo principale (vedi sotto), in `app/components/inspira/ui/` del progetto Nuxt.
4. Se il componente aggiunge dipendenze, scrivile in `sito/docs/` insieme al peso stimato.
5. Applica i controlli sotto prima di dire che è fatto.

## Controlli obbligatori (vincoli del progetto)
- **Reduced-motion.** Quasi nessun componente lo gestisce (solo TracingBeam, HtmlInCanvas, CubeCarousel e DirectionAwareHover lo citano nel sorgente). Per ogni componente usato, `prefers-reduced-motion: reduce` deve dare una versione ferma ma completa del contenuto. Si aggiunge noi.
- **Contenuto leggibile senza effetto.** Testi animati (typewriter, hyper-text, encrypted-text, blur-reveal): il testo reale deve stare nel DOM, leggibile da screen reader e crawler. Mai testo importante generato solo da canvas o shader.
- **Richieste esterne.** Verificate nel sorgente: `LinkPreview` chiama `api.microlink.io` (invia gli URL a terzi: non usarlo), `SVGMask` e `ShaderToy` caricano immagini da `cdn.inspira-ui.com` e `framerusercontent.com` (scaricale e servile da noi). Le demo usano immagini `picsum.photos`: non copiare i dati demo. Il sito è cookieless: nessuna chiamata a terzi.
- **375 / 768 / 1440 px**, nessun overflow orizzontale; i componenti con canvas WebGL su mobile vanno testati o sostituiti da un fondale statico.
- **Contrasto AA** sui testi sopra sfondi animati, misurato nel punto peggiore del ciclo.
- **Tastiera e focus:** pulsanti e card interattive devono essere raggiungibili e avere focus visibile. Cursori personalizzati (`cursors/`) non sostituiscono il cursore nativo.
- **Peso.** Three/ogl/gsap solo se l'effetto è il «momento firma» della pagina; gli altri effetti restano in CSS e `motion-v`.
- **Colori e font** vengono dal sistema di design del progetto, non dai default del componente. Se un componente ha il look «template Inspira» così com'è, non è adatto.

## Verificato nel sorgente (commit eec920b, licenza MIT)
Nessun `eval`, `new Function`, `document.cookie`, `localStorage` o `sendBeacon` nei componenti. Le uniche richieste di rete sono quelle elencate sopra.

## Cosa non fa
Non sceglie lo stile, non sostituisce `scroll-craft` o `awwwards-3d` per il disegno delle sezioni, non scrive testi. Dà i mattoni; la direzione viene dalle fasi 1-3.
