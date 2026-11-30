![skills](docs/it/banner.png)

[English](README.md) · **Italiano**

Le skill, i server MCP e gli strumenti che uso con Claude Code e Claude Desktop, divisi in 8 pack. Installi un pack in un colpo solo, o un plugin da solo. Solo l'essenziale `fundamentals` contiene codice riscritto; ogni altra voce punta al repo originale e segue l'ultima versione.

## Installa

```
/plugin marketplace add giofornari/skills
/plugin marketplace add thedotmack/claude-mem
/plugin install 1-pack-fundamentals@giofornari
```

`claude-mem` sta nel suo marketplace: aggiungilo prima, o l'installazione del pack fallisce. Poi `/reload-plugins`.

- **Un plugin:** `/plugin install <plugin>@giofornari`. Sfoglia tutto con `/plugin`.
- **Claude Desktop:** Customize > Plugins > Add marketplace > `giofornari/skills` (e `thedotmack/claude-mem`), poi scegli un pack.
- **Da un agente:** di' a Claude *"Installa il marketplace `giofornari/skills` e il pack `<pack>`"*. Prima leggi i [Prerequisiti](#prerequisiti) per `codegraph`, `awwwards-mcp`, `graphify`, `camoufox`, `agent-reach` e `openmontage`.

## Pack

![Marketplace map](docs/map.it.png)

| Pack | Per | Token |
|---|---|---:|
| `1-pack-fundamentals` | Metodo di lavoro, pianificazione, debug, intelligenza sul codice | ~3.704 |
| `2-pack-context-memory` | Memoria tra le sessioni, contesto più leggero | ~3.710 |
| `3-pack-design` | Design di interfacce, gusto, testi che restano | ~4.417 |
| `4-pack-design-advanced` | 3D, euristiche UX, design review | ~1.481 |
| `5-pack-learning` | Capire codebase, creare slide e diagrammi | ~1.648 |
| `6-pack-research` | Ricerca web, scraping, navigazione | ~1.214 |
| `7-pack-content-creation` | Video, motion graphics, contenuti dalle piattaforme | ~8.578 |
| `8-pack-marketing-strategy` | SEO, conversione, vendite, marketing | ~25.686 |

**Token** è ciò che un pack o un plugin aggiunge a ogni sessione prima che tu lo usi, misurato con `claude plugin details`. I plugin con tag `bonus`, i due plugin dei repo interi e i plugin usciti dal pack Fundamentals non fanno parte di nessun pack.


<details>
<summary>Come è fatto il catalogo</summary>

Una voce è un **pack** (un plugin vuoto le cui `dependencies` sono i suoi membri), l'**essenziale** `fundamentals` (skill riscritte da plugin con licenza permissiva; fonti in `plugins/fundamentals/NOTICE`), un **plugin** (un puntatore a un repo originale), una **skill estratta** (una sola skill di un repo grande, ~20-130 token invece di 1.000+) o un **plugin locale** (in `plugins/`). Il catalogo è `.claude-plugin/marketplace.json`, unica fonte di verità.

</details>

## Plugin

### Fundamentals

![Fundamentals](docs/it/cat-1-fundamentals.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`fundamentals`](./plugins/fundamentals) | Essenziale: sette skill: sei fuse da più plugin (interview, idea-to-tickets, root-cause-debug, discipline, orchestrate-agents, launch-checklist) più efficacia. Un hook carica discipline prima della prima modifica al codice | 7 skill + hook | ~190 |
| [`superpowers`](https://github.com/obra/superpowers) | Framework di skill e metodo di sviluppo: brainstorming, piani, TDD, debug, review | 15 skill | ~706 |
| [`ponytail`](https://github.com/DietrichGebert/ponytail) | Fa ragionare l'agente come il dev senior più pigro: minimo, niente over-engineering | 6 skill | ~430 |
| [`codegraph`](./plugins/codegraph) | CodeGraph MCP: grafo di conoscenza del codice (simboli, chiamanti, impatto). Richiede la CLI installata: npm install -g @colbymchenry/codegraph | MCP | ~0 |
| [`humanizer`](https://github.com/blader/humanizer) | Toglie dal testo i segni di scrittura generata dall'AI | 1 skill | ~90 |
| [`teach`](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/teach) | Insegna all'utente una nuova abilità o un concetto, dentro questo workspace | 1 skill | ~18 |
| [`be-ambitious`](https://github.com/robonuggets/be-ambitious) | Alza il livello di un compito o di un prompt con altitudine, profondità e raggio di Felix Rieseberg, poi fa il lavoro | 1 skill | ~162 |

Nel pack c'è anche `claude-mem`. Viene dal suo marketplace (`thedotmack`), elencato in Context & Memory.

**Disponibili a parte** (fuori dal pack, si installano uno per uno). I primi otto sono usciti dal pack quando è arrivato `fundamentals`:

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`andrej-karpathy-skills`](https://github.com/multica-ai/andrej-karpathy-skills) | Un CLAUDE.md di linee guida dalle note di Karpathy sugli errori tipici degli LLM nel codice | 1 skill | ~66 |
| [`grill-me`](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/grill-me) | Un'intervista implacabile per affinare un piano o un design | 1 skill | ~17 |
| [`grill-with-docs`](https://github.com/mattpocock/skills/tree/HEAD/skills/engineering/grill-with-docs) | Intervista implacabile che crea anche i documenti (ADR e glossario) mentre procede | 1 skill | ~35 |
| [`grilling`](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/grilling) | Interroga l'utente senza sconti su un piano, una decisione o un'idea | 1 skill | ~43 |
| [`improve-codebase-architecture`](https://github.com/mattpocock/skills/tree/HEAD/skills/engineering/improve-codebase-architecture) | Cerca nel codice occasioni per approfondire i moduli, le presenta in un report HTML e poi le discute | 1 skill | ~46 |
| [`triage`](https://github.com/mattpocock/skills/tree/HEAD/skills/engineering/triage) | Porta issue e PR esterne attraverso una macchina a stati di ruoli di triage, con brief pronti per gli agenti | 1 skill | ~38 |
| [`retro`](https://github.com/mattpocock/skills/tree/HEAD/skills/engineering/retro) | Fa una retrospettiva su una sessione di coding | 1 skill | ~14 |
| [`writing-for-agents`](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/writing-for-agents) | Come scrivere documenti pensati per gli agenti | 1 skill | ~35 |
| [`mattpocock-skills`](https://github.com/mattpocock/skills) | L'intero repo mattpocock/skills | 27 skill | ~1.169 |
| [`interview-me`](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/interview-me) | Fa emergere ciò che l'utente vuole davvero, non ciò che pensa di dover volere | 1 skill | ~128 |
| [`idea-refine`](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/idea-refine) | Trasforma idee grezze in concetti netti e attuabili, con pensiero divergente e convergente | 1 skill | ~90 |
| [`debugging-and-error-recovery`](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/debugging-and-error-recovery) | Guida un debug sistematico fino alla causa radice | 1 skill | ~95 |
| [`shipping-and-launch`](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/shipping-and-launch) | Prepara i lanci in produzione | 1 skill | ~78 |
| [`agent-skills`](https://github.com/addyosmani/agent-skills) | L'intero repo addyosmani/agent-skills: skill di ingegneria di livello produzione | 34 skill | ~2.947 |

### Context & Memory

![Context & Memory](docs/it/cat-2-context-memory.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`honcho`](https://www.npmjs.com/package/@honcho-ai/claude-honcho) | Memoria persistente per le sessioni di Claude Code con Honcho | 7 skill + MCP | ~167 |
| [`claude-mem`](https://github.com/thedotmack/claude-mem/tree/HEAD/plugin) | claude-mem di thedotmack: cattura, comprime e reinietta ciò che l'agente ha fatto tra una sessione e l'altra | 30 skill + MCP | ~2.141 |
| [`caveman`](https://github.com/JuliusBrussee/caveman) | Modalità di output telegrafico e strumenti per risparmiare token | 23 skill | ~1.366 |
| [`graphify`](./plugins/graphify) | Installa Graphify, la CLI che trasforma il codice in un grafo di conoscenza, con il suo installer ufficiale | 1 skill | ~36 |

### Design

![Design](docs/it/cat-3-design.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`impeccable`](https://github.com/pbakaus/impeccable/tree/HEAD/plugin) | Vocabolario di design per gli agenti: guida con rifinitura e coraggio | 1 skill | ~312 |
| [`taste-skill`](https://github.com/Leonxlnx/taste-skill) | Direzione artistica per siti, pagine prodotto e dashboard (taste-skill v2) | 1 skill | ~243 |
| [`emil-kowalski-skills`](https://github.com/emilkowalski/skills) | Le skill di Emil Kowalski per designer e ingegneri: animazioni, rifinitura UI, design engineering | 16 skill | ~1.902 |
| [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Intelligenza di design: stili, palette, tipografia e linee guida UX consultabili | 7 skill | ~709 |
| [`made-to-stick`](https://github.com/wondelai/skills/tree/HEAD/made-to-stick) | Scrivi messaggi che vengono capiti, ricordati e portano all'azione con la checklist SUCCESs | 1 skill | ~158 |
| [`benjitaylor-skills`](https://github.com/benjitaylor/skills) | Stageshow: interfacce di prodotto finte ma credibili, come immagini fisse, card di funzionalità, demo con cursore e bento grid, in React | 1 skill | ~160 |
| [`awwwards-mcp`](./plugins/awwwards-mcp) | Awwwards MCP: ispirazione di design dai siti premiati, con screenshot reali, DNA del design e catture dal vivo | MCP | ~0 |
| [`awwwards-skills`](https://github.com/INSANE0777/awwwards-skills) | Skill per awwwards-mcp: ricreare un sito, studio del movimento, ciclo per sezioni, DESIGN.md, setup e riparazione | 8 skill | ~933 |
| [`frontend-atlas`](./plugins/frontend-atlas) | Ricettario di implementazione 2026 verificato per front end da Awwwards: 474 ricette | 1 skill | ~400 |
| [`taste-variants`](./plugins/taste-variants) | Varianti di design taste: GPT taste, minimalista, brutalista, high-end visual design, Stitch, redesign, brandkit | 10 skill | ~1,010 |

### Design Advanced

![Design Advanced](docs/it/cat-4-design-advanced.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`threejs-skills`](https://github.com/CloudAI-X/threejs-skills) | Three.js: scena, geometrie, materiali, shader, animazione, postprocessing, React Three Fiber | 13 skill | ~1.034 |
| [`ux-heuristics`](https://github.com/wondelai/skills/tree/HEAD/ux-heuristics) | Valuta e migliora l'usabilità di un'interfaccia con l'analisi euristica | 1 skill | ~157 |
| [`steve-jobs-design-review`](https://github.com/wondelai/skills/tree/HEAD/steve-jobs-design-review) | Rivede design, prodotti e funzioni con gli standard di Steve Jobs: semplicità spietata, focus, eccellenza end-to-end | 1 skill | ~221 |
| [`hallmark`](https://github.com/Nutlope/hallmark/tree/HEAD/skills) | Skill di design contro l'estetica anonima dell'AI | 1 skill | ~69 (fuori dal pack: la descrizione non passa la validazione di Claude.ai) |
| [`web3d-craft`](./plugins/web3d-craft) | Siti 3D e scroll da Awwwards: shader WebGL, coreografia dello scroll, clonazione di sezioni, Inspira UI | 7 skill | ~1,850 |
| [`blender-3d`](./plugins/blender-3d) | Skill Blender 5: flusso bpy, luci, PBR, texturing, simulazioni, render, geometry nodes, camera, macchine procedurali | 11 skill | ~2,110 |

### Learning

![Learning](docs/it/cat-5-learning.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`understand-anything`](https://github.com/Egonex-AI/Understand-Anything/tree/HEAD/understand-anything-plugin) | Trasforma qualsiasi codebase in un grafo di conoscenza interattivo da esplorare e interrogare | 9 skill | ~870 |
| [`anatomy`](https://github.com/wheresryan22/anatomy) | Illustrazioni isometriche interattive e dettagliate | 1 skill | ~259 |
| [`ppt-master`](https://github.com/hugohe3/ppt-master/tree/HEAD/skills) | Trasforma documenti o argomenti in presentazioni PowerPoint native | 1 skill | ~139 |
| [`diagram-design`](https://github.com/cathrynlavery/diagram-design) | Design editoriale dei diagrammi | 7 skill | ~380 |

**Disponibili a parte** (fuori dal pack, si installano uno per uno):

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`i-have-adhd`](https://github.com/ayghri/i-have-adhd) | Evita che l'agente seppellisca la risposta: risposte adatte all'ADHD | 1 skill | ~67 |
| [`academic-pptx-skill`](https://github.com/Gabberflast/academic-pptx-skill) | Presentazioni accademiche (talk, seminari, tesi): titoli d'azione, argomento strutturato, standard di citazione | 1 skill | ~205 |
| [`education-agent-skills`](https://github.com/GarethManning/education-agent-skills/tree/HEAD/skills) | 165 skill basate su evidenze per insegnanti, dirigenti scolastici ed EdTech: pedagogia, scienze dell'apprendimento, curricolo, valutazione | 165 skill | ~10.262 |

### Research

![Research](docs/it/cat-6-research.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`firecrawl`](https://github.com/firecrawl/firecrawl-claude-plugin) | Firecrawl: scrape, crawl, ricerca ed estrazione dal web come dati pronti per gli LLM | 3 skill + MCP | ~180 |
| [`exa`](https://github.com/exa-labs/exa-mcp-server) | Ricerca web, deep research ed estrazione di contenuti con Exa | 2 skill + MCP | ~134 |
| [`tavily`](https://github.com/tavily-ai/skills) | Ricerca, estrazione, crawl e research con Tavily | 8 skill | ~900 |
| [`camoufox`](./plugins/camoufox) | Camoufox MCP: navigazione con Firefox anti-rilevamento (navigate, content, screenshot, click, fill, evaluate) | MCP | ~0 |

**Disponibili a parte** (fuori dal pack, si installano uno per uno):

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`last30days`](https://github.com/mvanhorn/last30days-skill) | Ricerca qualsiasi argomento su Reddit, X, YouTube e HN negli ultimi 30 giorni | 1 skill | ~67 |
| [`career-ops`](https://github.com/career-ops-hq/career-ops) | Agente AI open source per la ricerca di lavoro | 1 skill | ~75 |

### Content Creation

![Content Creation](docs/it/cat-7-content-creation.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`openmontage`](https://github.com/calesthio/OpenMontage) | Produzione video agentica OpenMontage: le sue 91 skill. La pipeline completa richiede il progetto clonato | 91 skill | ~7.762 |
| [`agent-reach`](https://github.com/Panniantong/Agent-Reach) | Permette all'agente di leggere e cercare su internet attraverso più piattaforme. Serve la CLI Agent-Reach | 1 skill | ~88 |
| [`hyperframes`](https://github.com/heygen-com/hyperframes) | Scrivi HTML, renderizza video: tutte le skill HyperFrames in un solo bundle | 7 skill | ~551 |
| [`remotion`](https://github.com/remotion-dev/claude-code-plugin) | Remotion: video programmatici con React. Best practice, sottotitoli, rendering, studio e altro | 12 skill | ~177 |

### Marketing & Strategy

![Marketing & Strategy](docs/it/cat-8-marketing-strategy.png)

| Plugin | Cosa fa | Carica | Token |
|---|---|---|---|
| [`seo`](https://github.com/AgriciDaniel/claude-seo) | Suite SEO: 26 skill e 19 sub-agent per audit, SEO tecnica, schema, GEO, backlink, SEO locale ed e-commerce | 26 skill | ~3.123 |
| [`seo-extensions`](https://github.com/AgriciDaniel/claude-seo/tree/HEAD/extensions) | Skill SEO opzionali per Ahrefs, Bing Webmaster, Firecrawl, Matomo, Profound, SE Ranking e Unlighthouse. Ognuna richiede il proprio account o la propria API key | 7 skill | ~414 |
| [`marketing-cro`](https://github.com/wondelai/skills) | Framework di conversione e marketing: metodologia CRO, StoryBrand, Scorecard Marketing, Contagious, 1-Page Marketing Plan | 5 skill | ~788 |
| [`sales-influence`](https://github.com/wondelai/skills) | Framework di vendita e persuasione: psicologia dell'influenza di Cialdini, Predictable Revenue, Made to Stick, $100M Offers | 4 skill | ~694 |
| [`marketing-skills`](https://github.com/coreyhaines31/marketingskills) | Skill di marketing: CRO, copywriting, SEO e altro | 52 skill | ~10.629 |
| [`sales-skills`](https://github.com/louisblythe/Sales-Skills) | Skill di vendita per SDR, AE e responsabili commerciali: prospecting, discovery, gestione delle obiezioni, negoziazione, pipeline, bot SDR | 122 skill | ~10.038 |

## Altro da questa macchina

Fuori dai pack, si installano uno per uno. Cloud e Security non hanno ancora un pack. I token sono misurati solo per i plugin locali.

| Plugin | Cosa fa | Categoria |
|---|---|---|
| [`aws-core`](https://github.com/aws/agent-toolkit-for-aws/tree/HEAD/plugins/aws-core) | Skill AWS: CDK, CloudFormation, IAM, serverless, database, rete, osservabilità, Bedrock, Well-Architected | Cloud |
| [`gstack`](https://github.com/garrytan/gstack) | Skill di workflow di gstack (Garry Tan): revisione dei piani, QA, code review, ship e deploy, design review. Browse e QA richiedono il setup di gstack | Fundamentals |
| [`paseo-skills`](https://github.com/getpaseo/paseo/tree/HEAD/skills) | Orchestrazione di agenti con Paseo: passaggio di consegne, consulenti e comitati di agenti | Fundamentals |
| [`rtk-skills`](https://github.com/rtk-ai/rtk/tree/HEAD/.claude/skills) | Skill di ingegneria di Rust Token Killer: TDD, triage, semplificazione, performance | Fundamentals |
| [`find-skills`](https://github.com/vercel-labs/skills/tree/HEAD/skills/find-skills) | Trova e installa skill per un compito | Fundamentals |
| [`herdr-core`](https://github.com/herdrdev/herdr-core/tree/HEAD/skills/herdr-core) | Pilota da un agente il gestore di workspace da terminale Herdr | Fundamentals |
| [`red-team-skills`](https://github.com/SnailSploit/Claude-Red) | L'intero repo Claude-Red: skill di sicurezza offensiva per test autorizzati e CTF | Security |
| [`sickn33-3d-scroll`](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills) | Skill per esperienze web 3D e scroll (da vibeship-spawner-skills) | Design Advanced |
| [`scenario-blender`](https://github.com/scenario-labs/skills/tree/HEAD/skills/dcc/blender) | Skill Blender di Scenario: export, geometry nodes, hard surface, luci, texturing, UV baking | Content Creation |
| [`samber-copywriting`](https://github.com/samber/cc-skills/tree/HEAD/skills) | Copywriting: creatore di prosa e di tono di voce | Marketing & Strategy |
| [`dev-event-organizer-skills`](https://github.com/samber/dev-event-organizer-skills) | Operazioni per conferenze, meetup e hackathon: posizionamento, landing page, piano marketing, email, accessibilità | Marketing & Strategy |
| [`keyword-research`](https://github.com/aaron-he-zhu/aaron-marketing-skills/tree/HEAD/seo-geo/survey/keyword-research) | Keyword research per SEO e GEO | Marketing & Strategy |
| [`dataforseo-toolkit`](https://github.com/dataforseo/dataforseo-toolkit-skill) | Toolkit API DataForSEO per dati SERP, keyword e backlink. Serve un account DataForSEO | Marketing & Strategy |
| [`local-seo-manager`](https://github.com/alirezarezvani/claude-skills/tree/HEAD/marketing-skill/skills/local-seo-manager) | SEO locale: schede, citazioni, recensioni | Marketing & Strategy |
| [`elevenlabs-speech-to-text`](https://github.com/elevenlabs/skills/tree/HEAD/speech-to-text) | Trascrizione audio con ElevenLabs Scribe. Serve una chiave API ElevenLabs | Content Creation |
| [`remotion-motion-graphics`](https://github.com/haidrrrry/claude-remotion-skill/tree/HEAD/remotion-motion-graphics) | Regole Remotion per motion graphics: easing, tempi, composizione | Content Creation |
| [`scrittura-italiana`](https://github.com/hypnosdesign/claude-skill-scrittura-italiana) | Scrittura italiana contro la prosa che suona da IA (CC-BY-SA-4.0, solo puntatore) | Content Creation |
| [`marketing-local`](./plugins/marketing-local) | Marketing per il mercato italiano: copy di conversione, CRO e contesto di product marketing | Marketing & Strategy (~630 tokens) |
| [`content-local`](./plugins/content-local) | Umanizzatore italiano, storytelling, LinkedIn roast e generazione con Higgsfield | Content Creation (~1,270 tokens) |
| [`ctf-security`](./plugins/ctf-security) | Kit CTF: metodologia crypto (RSA, cifrari classici, ROT) e pwn (stack, memoria) | Security (~1,790 tokens) |
| [`workflow-local`](./plugins/workflow-local) | Skill di workflow personali: root via pkexec, secondo cervello, consigli, persuasione, app Herdr, Packet Tracer | Fundamentals (~900 tokens) |
| [`legacy-workflow`](./plugins/legacy-workflow) | Skill di workflow rimosse dai rispettivi upstream: cso, investigate, checkpoint, paseo-loop, write-a-skill (~870 token) | Fundamentals |

## Prerequisiti

- `codegraph`: serve la sua CLI, `npm install -g @colbymchenry/codegraph`. Il plugin registra solo il server MCP.
- `awwwards-mcp`: serve Node 22.13+. Il plugin esegue `npx -y awwwards-mcp`, che copre gli strumenti di ricerca e analisi. Gli strumenti di cattura e registrazione richiedono anche Playwright e ffmpeg-static installati globalmente; la skill `awwwards-setup` ti guida.
- `fundamentals`: l'hook che carica `discipline` prima della prima modifica al codice richiede `python3` nel PATH. Senza, l'hook non fa nulla e la skill funziona comunque quando la invochi.
- `claude-mem`: aggiungi prima il suo marketplace, `/plugin marketplace add thedotmack/claude-mem`.
- `graphify`: serve `uv`. La sua skill installa la CLI con l'installer di Graphify.
- `camoufox`: serve `uv`. Scarica il browser una volta con `uvx camoufox fetch`.
- `agent-reach`: installa la CLI dalla [guida di installazione](https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md). Il pacchetto PyPI con lo stesso nome è un altro progetto.
- `openmontage`: carica solo le skill. La pipeline completa richiede il progetto clonato (Python 3.10+, FFmpeg).
- `exa`, `firecrawl`, `tavily`: al primo uso servono una tua API key o un login.
- `seo`: include un hook che valida lo schema markup dopo ogni modifica a un file. `seo-extensions`: ogni skill richiede il proprio account o la propria API key.
- `caveman`, `hyperframes`: l'installazione del plugin salta le dipendenze Node, quindi installale a mano quando uno strumento le chiede.

## Aggiornamenti

Nessuna sorgente è bloccata e nessun manifest imposta una `version`, quindi ogni release o commit upstream conta come aggiornamento.

- Claude Code: aggiungi `"autoUpdate": true` al marketplace in `~/.claude/settings.json`:

  ```json
  {
    "extraKnownMarketplaces": {
      "giofornari": {
        "source": { "source": "github", "repo": "giofornari/skills" },
        "autoUpdate": true
      }
    }
  }
  ```

  A mano: `claude plugin marketplace update giofornari`, poi `claude plugin update <plugin>@giofornari`. Gli aggiornamenti si applicano alla sessione successiva o dopo `/reload-plugins`.
- Claude Desktop: Customize > Plugins, attiva **Sync automatically** per questo marketplace.

## Licenze

Ogni plugin mantiene la licenza e gli autori originali. `openmontage` è AGPL-3.0, `education-agent-skills` è CC BY-SA 4.0 e `andrej-karpathy-skills` non ne dichiara una. `remotion` è MIT come plugin, ma il framework Remotion ha una licenza propria: gratis per singoli e piccoli team, a pagamento per le aziende più grandi. Il contenuto originale di questo repo (manifest, server `camoufox`, skill `graphify`, wrapper `codegraph` e `awwwards-mcp`) è MIT. Anche `fundamentals` è MIT; le sue skill sono riscritte da donatori MIT e `plugins/fundamentals/NOTICE` li nomina uno per uno. Un donatore, `andrej-karpathy-skills`, non ha un file LICENSE e dichiara solo MIT.
