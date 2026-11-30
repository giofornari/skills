---
name: brain
description: |
  Capture and retrieval for the Notion second brain, across all four spaces
  (raccolta, scuola, dcs, agenzia). "/brain cattura <thing>" saves one thought,
  idea, link or note as a Note row, or one owed thing as an Impegni row.
  "/brain trova <query>" finds what is already in there.
  Use when: "salvami questo", "segnati che", "appuntati", "dove avevo scritto",
  "trova quella nota su", "cosa avevo salvato su".
allowed-tools:
  - Bash
  - Read
  - WebFetch
  - AskUserQuestion
  - mcp__claude_ai_Notion__notion-fetch
  - mcp__claude_ai_Notion__notion-create-pages
  - mcp__claude_ai_Notion__notion-search
  - mcp__claude_ai_Notion__notion-query-data-sources
  - mcp__claude_ai_Notion__notion-update-page
---

# brain

`$ARGUMENTS` selects the branch.

| `$ARGUMENTS` starts with | Read and follow |
|---|---|
| `cattura` | `~/.Codex/skills/brain/cattura.md` |
| `trova` | `~/.Codex/skills/brain/trova.md` |
| anything else | treat it as `cattura` if it is a statement, `trova` if it is a question; say which you chose |

## Constants

| | |
|---|---|
| `Note` data source | `collection://55bece28-2ef3-40e0-99b7-d33cb3cb9d4d` |
| `Impegni` data source | `collection://ee30721a-4dc4-4e5d-81a1-c581bcfb6fb6` |
| `Raccolta` page | `3e16bd63-a2bc-8144-b0f1-e050c9e64094` |
| `Scuola` page | `3e16bd63-a2bc-8106-9365-c7b88575d22c` |
| `DCS` page | `3e16bd63-a2bc-81e2-9b0d-d538feaf45d8` |
| `Agenzia` page | `3e16bd63-a2bc-81c3-af26-e801b8e6e47a` |

`Note`: `Spazio` ∈ `scuola` `dcs` `agenzia` `raccolta` · `Tipo` ∈ `pensiero`
`idea` `trovato` `salvato` `appunto-mio` · `Alias`, `Fonte` rich text.

`Impegni`: `Spazio` same four · `Contesto`, `Esito` rich text.

All options already exist. Writing a value outside these lists fails with
`validation_error: Invalid select value` — pick from the list or ask.

## Rules

- **Italian in everything he reads and everything written to Notion.**
- **`Esito` is a log, not a status.** Empty means nothing. Never nag about it,
  never fill it with `"in corso"`, never treat it as a state machine.
- **The only page edits permitted from this skill are `update_properties` and
  `insert_content`** — both additive. Never `replace_content`, never
  `update_content`, never `allow_deleting_content`. A row's body is appended
  to, never rewritten.
- **Never create a database.** Four exist — `Lezioni`, `Note`, `Impegni`,
  `Voti` — and four is the number. `Voti` belongs to `/scuola`; this skill
  neither reads nor writes it. The deny floor blocks creation anyway; this is
  here so it is not attempted.
- **Client-confidential detail stays out of `Raccolta` and out of any page
  title.** `dcs` and `agenzia` rows name the work, not the client's secrets.
