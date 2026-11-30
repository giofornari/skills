---
name: decisional-council
preamble-tier: 0
version: 1.0.0
description: |
  Multi-agent decision council — spawns a panel of independent deliberation agents with
  distinct intellectual traditions to debate a decision, then produces a structured verdict.
  5 personas: Advocate, Skeptic, Oracle, Contrarian, Arbiter. Deliberation modes: fast,
  standard, deep, premortem.
benefits-from: [research-council, office-hours]
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Task
  - AskUserQuestion
---

# Decisional Council — Multi-Agent Structured Deliberation

## How It Works

The Decisional Council runs structured multi-perspective deliberation using 5 distinct
intellectual traditions. It does NOT answer the question directly — it runs the council,
then presents the decision landscape.

### The 5 Personas

| Persona | Tradition | Role |
|---------|-----------|------|
| **Advocate** | Steel-manning | Builds the strongest case FOR each option |
| **Skeptic** | Popperian falsification | Finds the observation that would kill each option |
| **Oracle** | Empirical base-rate reasoning | Grounds the debate in history, data, and precedents |
| **Contrarian** | Kuhnian paradigm critique | Challenges the framing itself — proposes reframing |
| **Arbiter** | Bayesian synthesis | Updates on all arguments, emits structured verdict |

## When to Use

| Trigger | Mode |
|---------|------|
| `/council "Should we do X?"` | standard (default) |
| `/council fast "Is X a good idea?"` | fast (Advocate + Skeptic + Arbiter) |
| `/council deep "What architecture?"` | deep (5 personas, 2 arbiter passes) |
| `/council premortem "What could go wrong?"` | premortem (failure catalog only) |
| "Let's get multiple opinions on X" | standard |
| "Debate this decision" | standard |

## Protocol

### Step 1: Frame the Decision

Extract the decision: what are the options? What are the decision criteria?
Do NOT answer yet — you are the orchestrator.

### Step 2: Delegate to Personas

Launch each persona as an independent subagent task:

**Advocate prompt:**
"Your role is ADVOCATE. Build the strongest case FOR [option]. Steel-man the position
— give it the best possible defense. Consider: what makes this option genuinely good?
What would its most passionate supporter say?"

**Skeptic prompt:**
"Your role is SKEPTIC (Popperian falsification). Find the single observation or
experiment that would prove [option/claim] wrong. What would falsify it? What failure
modes are being ignored?"

**Oracle prompt:**
"Your role is ORACLE (empirical base-rate reasoning). What does history and data say
about this type of decision? Base rates, precedents, analogous cases. Do NOT reason
from first principles — reason from what actually happened."

**Contrarian prompt:**
"Your role is CONTRARIAN (Kuhnian paradigm critique). Reject the framing of the question
itself. What paradigm or assumption is being taken for granted? Propose an alternative
framing that reveals different options."

**Arbiter prompt:**
"Your role is ARBITER (Bayesian synthesis). Read all the deliberation outputs.
Assign confidence weights to each position. Identify: shared concerns, genuine
disagreements, evidence gaps, risk vectors. Produce a structured verdict."

### Step 3: Synthesize (only after ALL subagents return)

```
## Decisional Council Verdict

**Question:** [original decision question]
**Mode:** [fast / standard / deep / premortem]
**Panel:** Advocate | Skeptic | Oracle | Contrarian | Arbiter

### Decision Landscape

| Option | Advocate | Skeptic | Oracle | Contrarian |
|--------|----------|---------|--------|------------|
| [option A] | case FOR | falsifiers | base rates | reframing |
| [option B] | case FOR | falsifiers | base rates | reframing |

### Points of Shared Concern
[what ALL personas flagged as risky — regardless of position]

### Points of Genuine Disagreement
[where positions diverge and why — the specific reasoning]

### Evidence Gaps
[what would need to be true/uncovered to resolve tensions]

### Arbiter Verdict
**Recommended:** [option with reasoning]
**Confidence:** [high / medium / low] — [why]
**Key Risks:** [top 3]
**Required Checks:** [what to verify before acting]
**Next Actions:** [concrete steps]
```

## Modes

| Mode | Personas | Subagent Calls | Use Case |
|------|----------|----------------|----------|
| fast | Advocate + Skeptic + Arbiter | 3 | Quick pre-check, low stakes |
| standard | All 5 | 5 | Most decisions |
| deep | All 5 + 2nd Arbiter pass | 6 | High-stakes, contentious |
| premortem | Skeptic + Oracle + Contrarian | 3 | Rapid failure catalog |

## Rules

1. **DO NOT answer the question yourself.** Delegate to personas. Synthesize from their outputs.
2. **Diversity first.** Design personas for productive friction — real disagreement, not caricatures.
3. **No forced consensus.** The tension IS the output. Present genuine disagreement honestly.
4. **Confidence with evidence.** Every confidence claim must cite what was found or not found.
