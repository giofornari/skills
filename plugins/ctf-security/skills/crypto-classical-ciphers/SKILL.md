---
name: crypto-classical-ciphers
description: Solve classical cipher CTF challenges including Caesar cipher, ROT-N, Vigenère cipher with Autokey variant, substitution ciphers (monoalphabetic and polyalphabetic), transposition ciphers (rail-fence, columnar), Playfair cipher, and other historical encryption methods. Use when analyzing text-only ciphertext, challenges mentioning historical or classical ciphers, frequency analysis opportunities, or when ciphertext contains only letters without numbers. Includes automated solvers for Caesar/ROT-N with all 26 shifts, Vigenère key recovery using Kasiski examination and index of coincidence, frequency analysis for substitution ciphers, dcode.fr and CyberChef integration, complete statistical analysis tools, and English/Italian language frequency tables for OliCyber.IT challenges. Beginner-friendly entry point to CTF cryptography.
---

# Classical Ciphers for CTF Cryptography

Beginner-friendly guide to solving classical cipher challenges in CTFs. Classical ciphers are common entry-level crypto challenges that rely on pattern recognition and statistical analysis rather than complex mathematics.

## When to Use This Skill

Use this skill when you encounter:
- **Ciphertext with only letters** (A-Z, no numbers/special characters)
- Challenge mentions "classical", "historical", "ancient" ciphers
- **Caesar, ROT, Vigenère, substitution** keywords
- Text that "looks encrypted" but uses readable alphabet
- Challenges requiring **frequency analysis**
- **dcode.fr** or **CyberChef** tool recommendations

## Quick Cipher Identification

```
Only letters, uniform distribution → Vigenère or polyalphabetic
Only letters, peaked distribution → Caesar or substitution
Repeated patterns visible → Vigenère (repeating key)
No pattern, looks random → Modern crypto (not classical)
Rearranged but same letters → Transposition cipher
```

## Common Classical Ciphers

### 1. Caesar Cipher / ROT-N
**Easiest CTF cipher - always try first!**

```python
# Brute force all 26 shifts
for shift in range(26):
    plaintext = ''.join(chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
                        for c in ciphertext.upper())
    print(f"Shift {shift}: {plaintext}")
```

**Online**: dcode.fr/caesar-cipher (auto-solver)

### 2. Vigenère Cipher
**Most common classical cipher in CTFs**

**Attack Steps**:
1. Find key length (Kasiski examination or Index of Coincidence)
2. Split into Caesar-shifted groups
3. Frequency analysis on each group
4. Recover key

```python
# See scripts/vigenere_solver.py for full implementation
# Or use dcode.fr/vigenere-cipher (automatic solver)
```

### 3. Substitution Cipher
**Each letter maps to one other letter**

**Attack**: Frequency analysis
- Match ciphertext frequencies to English frequencies
- E, T, A, O, I, N are most common in English
- Look for common words (THE, AND, OF)

```python
# See scripts/frequency_analyzer.py and scripts/substitution_breaker.py
# Or use dcode.fr/monoalphabetic-substitution
```

### 4. Transposition Cipher
**Letters rearranged, not substituted**

**Types**:
- Rail Fence: Zigzag pattern
- Columnar: Write in columns, read in rows

**Tools**: dcode.fr/rail-fence-cipher, dcode.fr/columnar-transposition-cipher

## Essential Tools

### dCode.fr (Primary Tool)
**URL**: https://www.dcode.fr/

**Features**:
- **Cipher Identifier**: Automatic cipher type detection
- **Auto-Solvers**: Caesar, Vigenère, substitution, transposition
- **Frequency Analysis**: Built-in statistical tools

**Workflow**:
```
1. Visit dcode.fr
2. Use "Cipher Identifier" with your ciphertext
3. Try top 3 suggested ciphers
4. Use cipher-specific auto-solver
5. Verify result makes sense
```

### CyberChef
**URL**: https://gchq.github.io/CyberChef/

**Best for**:
- Quick ROT-N testing (ROT13, ROT47)
- Multi-layer decoding
- XOR with classical ciphers
- Frequency analysis visualization

### Python Scripts (This Skill)
**Automated solvers included**:
- `scripts/caesar_solver.py` - Brute force all shifts
- `scripts/vigenere_solver.py` - Full Vigenère breaker
- `scripts/frequency_analyzer.py` - Statistical analysis
- `scripts/substitution_breaker.py` - Monoalphabetic attack

## Frequency Analysis Basics

### English Letter Frequencies
```
E: 12.7%    T: 9.1%     A: 8.2%
O: 7.5%     I: 7.0%     N: 6.7%
S: 6.3%     H: 6.1%     R: 6.0%
```

**Common digraphs**: TH, HE, IN, ER, AN
**Common trigraphs**: THE, AND, ING, HER, FOR

### Italian Letter Frequencies (OliCyber.IT)
```
E: 11.8%    A: 11.7%    I: 11.3%
O: 9.8%     L: 6.5%     R: 6.4%
```

**See**: `references/frequency_tables.md` for complete data

## Typical Classical Cipher Workflow

### Step 1: Identify Cipher Type
```
1. Check character set (only letters? numbers? symbols?)
2. Calculate Index of Coincidence (IC)
   - IC ≈ 0.065: English plaintext or monoalphabetic
   - IC ≈ 0.045: Polyalphabetic (Vigenère)
   - IC ≈ 0.038: Random or modern crypto
3. Use dcode.fr Cipher Identifier
```

### Step 2: Try Automated Tools
```
1. dcode.fr auto-solvers (fastest for common ciphers)
2. CyberChef operations
3. Python scripts from this skill
```

### Step 3: Manual Analysis
```
1. Frequency analysis (scripts/frequency_analyzer.py)
2. Pattern recognition (look for THE, AND, etc.)
3. Kasiski examination (for Vigenère key length)
4. Trial and error with common patterns
```

### Step 4: Verify and Submit
```
1. Check if result is readable English/Italian
2. Look for flag format (CTF{...}, flag{...}, etc.)
3. Verify with challenge description
```

## Vigenère Cipher Deep Dive

**Most important classical cipher for CTFs**

### Attack Method 1: Kasiski Examination
```python
# Find repeating sequences
# Distance between repetitions = multiple of key length
# Example: "ABC" appears at positions 0, 15, 30
# GCD(15, 30) = 15 → key length likely 15 or factor of 15
```

### Attack Method 2: Index of Coincidence
```python
# Test different key lengths
# Correct key length shows higher IC (closer to 0.065)
# See scripts/vigenere_solver.py for implementation
```

### Attack Method 3: Frequency Analysis
```python
# Once key length known:
# 1. Split ciphertext into groups (every nth character)
# 2. Each group is Caesar cipher
# 3. Use frequency analysis on each group
# 4. Recover key character by character
```

**Automated**: dcode.fr/vigenere-cipher with automatic mode

## Common Pitfalls

### Pitfall 1: Case Sensitivity
```python
# Always normalize to uppercase for classical ciphers
ciphertext = ciphertext.upper()
# Remove non-letters
ciphertext = ''.join(c for c in ciphertext if c.isalpha())
```

### Pitfall 2: Assuming English
```python
# Italian challenges (OliCyber.IT) use Italian frequencies
# Check challenge source/language
# Use appropriate frequency table
```

### Pitfall 3: Ignoring dcode.fr
```python
# dcode.fr auto-solvers work on 90%+ of classical cipher CTF challenges
# Always try dcode.fr BEFORE manual analysis
# Saves significant time
```

### Pitfall 4: Over-Complicating
```python
# Start with simplest cipher (Caesar) before complex ones
# Try ROT13 first (common in CTFs)
# Don't assume advanced technique if simple one works
```

## Challenge Difficulty Guide

### Beginner (5-15 min)
- Caesar cipher / ROT-N
- Simple substitution with frequency hints
- Rail fence cipher with small rails
- Direct dcode.fr auto-solve

### Intermediate (15-30 min)
- Vigenère with unknown key length
- Substitution without frequency hints
- Multi-layer classical ciphers
- Custom variations of standard ciphers

### Advanced (30-60 min)
- Autokey Vigenère variant
- Playfair cipher
- Running key cipher
- Combination of multiple classical ciphers

## Python Quick Reference

### Caesar Solver
```python
def caesar_decrypt(ciphertext, shift):
    result = ""
    for char in ciphertext.upper():
        if char.isalpha():
            result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
        else:
            result += char
    return result

# Try all shifts
for shift in range(26):
    print(f"Shift {shift}: {caesar_decrypt(ciphertext, shift)}")
```

### Frequency Analysis
```python
from collections import Counter

def frequency_analysis(text):
    text = ''.join(c for c in text.upper() if c.isalpha())
    freq = Counter(text)
    total = sum(freq.values())

    for char, count in freq.most_common():
        percentage = 100 * count / total
        print(f"{char}: {count:4d} ({percentage:5.2f}%)")
```

### Index of Coincidence
```python
def index_of_coincidence(text):
    text = ''.join(c for c in text.upper() if c.isalpha())
    N = len(text)
    freq = Counter(text)

    ic = sum(n * (n - 1) for n in freq.values()) / (N * (N - 1))
    return ic

# Interpretation:
# IC ≈ 0.065: Monoalphabetic (Caesar, substitution)
# IC ≈ 0.045: Polyalphabetic (Vigenère)
# IC ≈ 0.038: Random or modern encryption
```

## Integration with CTF Workflow

1. **Identify**: Use cipher identification techniques
2. **Automate**: Try dcode.fr auto-solvers first
3. **Analyze**: Use frequency analysis if automation fails
4. **Manual**: Implement attack using provided scripts
5. **Verify**: Check result matches expected flag format
6. **Learn**: Document new techniques for future reference

## Key Principles

> **Remember**: Classical ciphers are **entry-level** CTF challenges designed to teach cryptanalysis basics. They should be solved quickly (< 30 minutes) using automated tools.

**Success Strategy**:
1. **dcode.fr first** - Solves 90%+ of classical cipher challenges automatically
2. **Start simple** - Try Caesar before Vigenère, try Vigenère before custom ciphers
3. **Use statistics** - Frequency analysis is your best friend
4. **Don't overthink** - If it looks like a classical cipher, it probably is

## Progressive Learning Path

### Beginner Start Here
1. Learn **Caesar cipher** (simplest)
2. Practice **frequency analysis** basics
3. Master **dcode.fr** tools
4. Try **Vigenère** with automatic solvers

### Intermediate Progress
1. Understand **Kasiski examination**
2. Learn **Index of Coincidence**
3. Practice manual **Vigenère breaking**
4. Study **substitution cipher** patterns

### Advanced Mastery
1. Master **Autokey Vigenère**
2. Learn **Playfair cipher**
3. Combine **multiple cipher layers**
4. Create **custom solvers**

---

**Quick Navigation**:
- Theory: [references/theory.md](references/theory.md)
- Techniques: [references/techniques.md](references/techniques.md)
- Tools Guide: [references/tools.md](references/tools.md)
- Frequency Tables: [references/frequency_tables.md](references/frequency_tables.md)
- CTF Examples: [references/writeups.md](references/writeups.md)
- Python Solvers: [scripts/](scripts/)
