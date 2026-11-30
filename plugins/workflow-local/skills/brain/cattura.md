# /brain cattura &lt;cosa&gt;

One thing in, one row out, in a single turn. Capture that asks questions is
capture that stops happening.

---

## Decide which database

**`Impegni`** if the thing is owed — to a client, to a teacher, to himself with
a real counterparty. *"devo mandare il preventivo a Autofficina"*.

**`Note`** for everything else: a thought, an idea, something found, something
saved, something he wrote himself.

If genuinely ambiguous, pick `Note` and say so in one clause. Do not ask.

---

## Fill the row

### `Note`

| Property | How |
|---|---|
| `Name` | the 3–8 word handle. **This is the thing he will recognise it by**, so make it concrete and specific — nouns from the thing itself, never a category label |
| `Spazio` | `scuola` `dcs` `agenzia` `raccolta` — infer from what he said; `raccolta` when nothing points elsewhere |
| `Tipo` | `pensiero` (his own thinking) · `idea` (something to maybe do) · `trovato` (someone else's, found) · `salvato` (a link or artefact kept) · `appunto-mio` (a note he wrote himself) |
| `Alias` | technical terms, acronyms, both language forms. **This is what makes it findable** — search is keyword-only here, so the words he might use later must literally be in this field |
| `Fonte` | a URL, or `chat <YYYY-MM-DD>` |

Body: what he actually said, kept. If he gave a URL and it is fetchable, fetch
it and put the substance in the body — that is worth one extra call, because a
bare link rots and a bare link is what a dead second brain is full of.

### `Impegni`

| Property | How |
|---|---|
| `Name` | the thing owed, as a thing, not as a task verb |
| `Spazio` | as above |
| `Contesto` | why it exists and to whom — enough that it still makes sense in two months |
| `Esito` | **leave empty.** It is an append-only log of what happened, filled later or never |

---

## Then

Confirm in one line, in Italian, with the row title. Nothing else — no
summary of what you saved back at him, no suggestion of what to capture next.

## Enrichment at read time, not now

`Alias` and `Tipo` on an old row get filled **the first time you touch that row
for any other reason** — see `trova.md`. There is no queue, no backlog, no
enrichment pass. A spool with a drain is a queue whatever it is called, and 20
unenriched rows is a psychological cost with no benefit.
