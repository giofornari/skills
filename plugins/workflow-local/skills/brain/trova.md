# /brain trova &lt;query&gt;

Find what is already in the store, and say honestly when it is not there.

---

## Search is keyword-only here, and that changes the method

`ai_search` reports `plan_required` on this Education Plus workspace. It does
not fail loudly — it **degrades to keyword search with no semantic fallback**.
So treat retrieval as a keyword problem and work it like one:

1. **`notion-search`** with his words.
2. If that is thin, **search the distinctive nouns instead of the phrase.** A
   token that appears on hundreds of rows is a stopword, and stopwords are the
   measured cause of every total miss. `Materia` and `Spazio` values are the
   worst offenders — they are selects precisely so they are not searched.
3. If he named a space or a subject, **filter instead of searching**: one
   `query-data-sources` call on `Note` with `Spazio = …` beats any query string.
4. `Alias` and `Contenuti` are rich text and therefore indexed; `Spazio`,
   `Tipo`, `Materia`, `Ora` are selects and are **not**. Search the first two.

**Say what you did and what you found, including nothing.** A confident
"non c'è niente" after three real attempts is a useful answer. A vague one is
worse than a miss, because he will stop trusting the store rather than the
search.

---

## Enrich the row you touched

The first time you open a `Note` row for any reason, if `Alias` is empty or
`Tipo` is unset, fill them from the row's own content and say you did.

- `update_properties` for `Alias` and `Tipo`.
- `insert_content` if the body is a bare link and the substance is missing.
- **Never `replace_content`, never `update_content`.** A row's body is appended
  to, never rewritten. What he wrote stays as he wrote it.

This is the whole enrichment mechanism. There is no batch, no queue, no
depth counter, and adding one later would be a regression, not a feature.

---

## Reading `Lezioni`

`/brain trova` may read lesson pages, but **the test-preparation path is
`/scuola verifica`**, which is built for it and logs the read for M2. If his
question is shaped like test preparation — a subject plus a date range, or the
word *verifica* — say so and hand it over rather than half-doing it here.
