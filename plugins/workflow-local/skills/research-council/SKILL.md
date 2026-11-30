---
name: research-council
preamble-tier: 0
version: 1.0.0
description: |
  Multi-agent research council — spawns a panel of independent research agents with
  different analytical approaches to investigate a topic in parallel, then synthesizes
  findings. Use for complex research questions where multiple perspectives are valuable.
  Research-backed: diversity of initial position outperforms expertise homogeneity.
benefits-from: [exa, websearch]
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - WebSearch
  - Exa
  - Task
  - AskUserQuestion
---

# Research Council — Multi-Agent Parallel Research

## How It Works

When a complex research question comes in, the Research Council:
1. **Composes** 3-5 expert agents with different analytical approaches
2. **Assigns** each a unique research angle and search strategy
3. **Runs** them in parallel via subagent tasks
4. **Synthesizes** findings into a structured report

## When to Use

Trigger phrases:
- "Research this topic deeply"
- "Get multiple perspectives on X"
- "I need a comprehensive analysis of X"
- "What do experts say about X"
- "Research Council: [question]"

## Protocol

### Phase 1: Compose (read the question, design the panel)

Analyze the question and design 3-5 research agents with:
- Different analytical traditions (qualitative, quantitative, empirical, first-principles, historical)
- Unique search/retrieval strategies
- Specific expertise angles relevant to the topic

Include at least one:
- **Skeptic** — finds counter-evidence and falsifiers
- **Synthesizer** — connects findings across domains
- **Domain expert** — deep knowledge of the specific area

### Phase 2: Research (parallel subagents)

Launch each agent as an independent subagent with:
- Their specific research angle and search strategy
- Budget: 3-5 searches + 2-3 deep reads
- Goal: return 3-5 key findings with sources

### Phase 3: Synthesize

Read all agent outputs and produce:

```
## Research Council Synthesis

**Question:** [original question]
**Panel:** [agent names and roles]

### Findings by Theme
[thematic grouping of findings across agents, not per-agent]

### Points of Agreement
[what all or most agents converged on]

### Points of Disagreement / Tension
[where agents found contradictory evidence or different interpretations]

### Confidence Assessment
[H: high confidence / M: medium / L: low — per key claim]

### Gaps & Next Research Directions
[what remains unknown or disputed]

### Sources
[consolidated source list with credibility notes]
```

## Output Contract

The synthesis is NOT a per-agent summary. It is a **thematic map** of what the research revealed — organized by question, not by who found what.

Cost: ~5-15 subagent calls depending on depth.
