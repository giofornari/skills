---
name: crypto-general-methodology
description: Comprehensive methodology for solving CTF cryptography challenges including workflow guidance, cipher identification, reconnaissance techniques, tool selection strategy, and challenge categorization. Use when approaching any crypto CTF challenge, need to identify unknown ciphers or encodings, select appropriate tools (dcode.fr, factordb, CyberChef, SageMath, RsaCtfTool), develop attack strategies, or understand crypto challenge patterns. Covers classical ciphers, RSA, AES, block ciphers, PRNG, hash functions, zero-knowledge proofs, encoding detection, and cross-category exploitation techniques. Includes decision trees, cheatsheets for SageMath and PyCryptodome, and systematic approaches for reconnaissance and cryptanalysis.
---

# CTF Cryptography General Methodology

A foundational skill providing systematic workflows, reconnaissance techniques, tool selection guidance, and challenge categorization for solving cryptography challenges in CTF competitions.

## Overview

This skill provides the **framework and methodology** for approaching any cryptography challenge. It complements specialized crypto skills (RSA attacks, classical ciphers, etc.) by offering:

1. **Systematic workflow** for solving crypto challenges (6-step process)
2. **Reconnaissance techniques** for identifying unknown ciphers and encodings
3. **Tool selection strategy** for choosing the right tools for each challenge type
4. **Challenge categorization** taxonomy to quickly classify and attack
5. **Common tricks and patterns** that appear across different crypto categories
6. **Quick reference cheatsheets** for essential tools and libraries

## When to Use This Skill

Use this skill when you:
- **Start any new crypto challenge** - Follow the systematic workflow
- **Face an unknown cipher/encoding** - Use reconnaissance techniques
- **Need to choose the right tool** - Consult the tool selection strategy
- **Want to identify challenge type** - Use challenge categorization
- **Feel stuck** - Review common tricks and patterns for insights

## Core Methodology: 6-Step Workflow

For the complete detailed workflow, see **[references/workflow.md](references/workflow.md)**.

### Quick Summary

```
1. GATHER INFORMATION
   └─> Collect all data, read description, note flag format

2. UNDERSTAND THE CRYPTOSYSTEM
   └─> Identify algorithm, analyze code, understand math

3. IDENTIFY WEAKNESSES
   └─> Find implementation flaws, parameter issues, known vulnerabilities

4. DEVELOP A STRATEGY
   └─> Plan attack approach, consider alternatives

5. IMPLEMENT THE ATTACK
   └─> Use tools or write scripts, verify results, iterate

6. EXTRACT THE FLAG
   └─> Recover plaintext, validate format, submit
```

**Key Principle**: CTF challenges exploit **implementation flaws**, not theoretical algorithm breaks. Focus on how crypto is misused, not breaking the algorithm itself.

## Reconnaissance: Identifying Unknown Ciphers

For comprehensive identification techniques, see **[references/reconnaissance.md](references/reconnaissance.md)**.

### Quick Start

**First steps for unknown data**:
1. Use **CyberChef Magic** operation (auto-detects encodings)
2. Try **dCode Cipher Identifier** (for classical ciphers)
3. Perform **frequency analysis** (if text-based)
4. Check **file characteristics** (length patterns, character sets)

### Common Indicators

| Observation | Likely Challenge Type |
|-------------|----------------------|
| Large numbers (1024+ bits), n/e/c provided | RSA cryptography |
| Length multiple of 16 bytes | AES/block cipher |
| Only letters A-Z | Classical cipher |
| Base64-like characters ending in = | Encoded data (not encrypted) |
| Source code with `random.*` | PRNG challenge |

**Remember**: Always try **decoding before cryptanalysis**. Many challenges are encoding, not encryption.

## Tool Selection Strategy

For complete tool overview and selection guidance, see **[references/tools_overview.md](references/tools_overview.md)**.

### Essential Tools by Category

**Quick Analysis**:
- **CyberChef** (https://gchq.github.io/CyberChef/) - Unknown encodings, data transformations
- **dCode** (https://www.dcode.fr/) - Classical cipher identification and solving
- **factordb** (http://factordb.com/) - RSA factorization database (check FIRST for any RSA)

**Automated Attacks**:
- **RsaCtfTool** - Automated RSA vulnerability detection (30+ attack methods)
- **dCode auto-solvers** - Classical cipher automatic solving
- **John the Ripper / Hashcat** - Password cracking, hash attacks

**Implementation**:
- **Python + PyCryptodome** - Custom crypto scripts (see cheatsheet)
- **SageMath** - Advanced mathematical attacks (Wiener's, Coppersmith's, lattices)
- **z3 Solver** - Constraint solving for custom crypto schemes

### Tool Selection Flow

```
Unknown challenge → CyberChef Magic / dCode Identifier
                    ↓
RSA challenge → factordb (5 sec) → RsaCtfTool (5 min) → SageMath (manual)
                    ↓
Classical cipher → dCode auto-solver → Manual frequency analysis
                    ↓
Block cipher → Python + PyCryptodome → Mode-specific attacks
                    ↓
Custom/complex → z3 Solver / SageMath / Manual analysis
```

## Challenge Types and Categorization

For detailed challenge taxonomy with vulnerabilities and attacks, see **[references/challenge_types.md](references/challenge_types.md)**.

### Main Categories

**A. RSA Encryption** - Asymmetric, large numbers, public/private keys
- Common attacks: Factorization, Wiener's attack, small exponents, common modulus

**B. AES / Block Ciphers** - Symmetric, 16-byte blocks, modes (ECB/CBC/CTR)
- Common attacks: ECB patterns, CBC padding oracle, bit flipping

**C. Classical Ciphers** - Historical, letter-only, frequency analyzable
- Common attacks: Frequency analysis, Kasiski examination, brute force

**D. PRNG / Randomness** - Weak seeds, predictable outputs
- Common attacks: Seed recovery, state prediction, brute force

**E. Zero-Knowledge Proofs & Protocols** - Interactive systems, proof schemes
- Common attacks: Replay attacks, parameter exploitation, implementation flaws

**F. Hash Functions** - Fixed-length outputs, integrity verification
- Common attacks: Collisions (MD5/SHA-1), length extension, weak MACs

### Quick Identification Flowchart

```
Large numbers + n/e/c? → RSA
Block length × 16? → AES/Block Cipher
Only letters? → Classical
random.* in code? → PRNG
Fixed 32/16 byte output? → Hash
Protocol interactions? → ZK/Protocol
```

## Common Tricks Across All Categories

For comprehensive pattern catalog, see **[references/common_tricks.md](references/common_tricks.md)**.

### Universal Patterns

1. **Implementation Over Algorithm** - Challenges exploit misuse, not algorithm breaks
2. **Mathematical Relationships** - Multiple values have exploitable relationships (GCD, XOR properties)
3. **Information Leakage** - Side channels (errors, timing, behavior differences)
4. **Small Parameter Spaces** - "Large" spaces are actually brute-forceable
5. **Reuse Vulnerabilities** - Key/IV/nonce reuse is almost always exploitable
6. **Encoding vs Encryption** - Many "crypto" challenges are just encoding
7. **Hybrid Weaknesses** - Attack the weakest link in the chain
8. **Intentional Hints** - Authors guide via variable names, comments, filenames

### CTF-Specific Shortcuts

**For ANY RSA challenge**: Check factordb.com FIRST (often intended solution)
**For unknown classical cipher**: Use dCode auto-solver FIRST
**For unknown encoding**: Use CyberChef Magic FIRST
**For any RSA parameters**: Run RsaCtfTool FIRST (automated attacks)

## Quick Reference Cheatsheets

Located in **assets/cheatsheets/** directory:

### Programming & Tools
- **[sage_cheatsheet.md](assets/cheatsheets/sage_cheatsheet.md)** - SageMath operations for CTF crypto
  - Number theory, RSA attacks, discrete log, elliptic curves, lattices, Wiener's attack code
- **[pycrypto_cheatsheet.md](assets/cheatsheets/pycrypto_cheatsheet.md)** - PyCryptodome library reference
  - AES operations, RSA, hashing, number utilities, common CTF patterns

### Decision Support
- **[tool_decision_tree.md](assets/cheatsheets/tool_decision_tree.md)** - Which tool for which challenge
  - Flowchart for tool selection, quick reference matrix
- **[online_tools.md](assets/cheatsheets/online_tools.md)** - Online crypto tools guide
  - CyberChef, dCode, factordb usage and integration

## Workflow Integration

### Starting a Challenge

1. **Read this skill** to understand the systematic approach
2. **Use reconnaissance techniques** to identify challenge type (see references/reconnaissance.md)
3. **Categorize the challenge** using challenge_types.md taxonomy
4. **Select appropriate tools** using tools_overview.md guidance
5. **Check common tricks** if stuck (see references/common_tricks.md)
6. **Follow the 6-step workflow** systematically (see references/workflow.md)

### When Stuck

1. **Re-examine your understanding** - Have you correctly identified the cipher?
2. **Check common tricks** - Does this match a known pattern?
3. **Try automated tools** - Have you exhausted automated approaches?
4. **Verify your approach** - Is the attack appropriate for the weakness?
5. **Pivot if necessary** - After 15-20 minutes, try a different approach

### Time-Saving Principles

- **Automate first, manual second** - Use existing tools before custom code
- **Start simple** - Try decoding, then known-weak attacks, then advanced
- **Document everything** - Track attempts to avoid repetition
- **Know when to pivot** - Don't spend >20 minutes on one approach without progress

## Integration with Other Skills

This methodology skill **complements specialized skills**:

- **crypto-rsa-attacks** - For RSA-specific attack implementations
- **crypto-classical-ciphers** - For detailed classical crypto techniques
- **crypto-aes-block-ciphers** - For symmetric crypto exploitation
- Other specialized crypto skills as needed

**Usage pattern**: Use this skill for **overall approach and tool selection**, then invoke specialized skills for **specific attack implementation**.

## Learning Path

### For Beginners
1. Start with **workflow.md** to understand the systematic process
2. Practice **reconnaissance.md** techniques on sample ciphertexts
3. Familiarize with **online tools** (CyberChef, dCode, factordb)
4. Learn **common tricks** to recognize patterns faster

### For Intermediate
1. Master **tool selection** for quick problem categorization
2. Study **challenge_types.md** to recognize vulnerabilities quickly
3. Learn **PyCryptodome** for custom implementations
4. Build personal toolkit of useful scripts

### For Advanced
1. Master **SageMath** for complex mathematical attacks
2. Recognize **subtle patterns** and meta-tricks
3. Develop intuition for **attack selection** without following full workflow
4. Contribute back: Document new patterns you discover

## Remember

> **"In CTF crypto, the algorithm is rarely the weakness. The weakness is in how humans implement, configure, or use the algorithm."**

Focus on:
- **Implementation flaws** over theoretical breaks
- **Parameter choices** that enable attacks
- **Usage patterns** that leak information
- **Automated tools** before custom solutions
- **Systematic approach** over random attempts

Master this methodology and you'll solve crypto challenges dramatically faster. The framework scales from beginner to advanced challenges - adapt the depth of analysis to the challenge complexity.

---

**Quick Access**:
- Workflow: [references/workflow.md](references/workflow.md)
- Reconnaissance: [references/reconnaissance.md](references/reconnaissance.md)
- Tools: [references/tools_overview.md](references/tools_overview.md)
- Challenge Types: [references/challenge_types.md](references/challenge_types.md)
- Common Tricks: [references/common_tricks.md](references/common_tricks.md)
- Cheatsheets: [assets/cheatsheets/](assets/cheatsheets/)
