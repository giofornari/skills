---
name: crypto-rsa-attacks
description: Exploit RSA vulnerabilities in CTF challenges including factorization attacks (factordb lookup, Fermat factorization, Pollard rho), Wiener's attack on small private exponents, small public exponent attacks (low e, Hastad broadcast), common modulus attacks, padding oracle attacks, multi-prime RSA, Franklin-Reiter related message attacks, and Coppersmith methods. Use when analyzing RSA encryption challenges, working with public keys (n, e, d, p, q, c parameters), attacking weak RSA implementations, recovering plaintexts from RSA ciphertexts, exploiting mathematical relationships in RSA systems, or factoring composite numbers. Includes RsaCtfTool automation, factordb integration, SageMath implementations for Wiener and lattice attacks, complete working Python scripts for all major RSA attack categories, and practical CTF examples from ASIS, CSAW, PlaidCTF, Google CTF, and other major competitions.
---

# RSA Attacks for CTF Cryptography

Comprehensive techniques for exploiting RSA implementations in CTF challenges. RSA is the most common public-key cryptosystem in CTFs (40%+ of crypto challenges), typically exploiting mathematical weaknesses or implementation flaws.

## When to Use This Skill

Use this skill when you encounter:
- RSA encryption/decryption challenges
- Public key files (`.pem`, `.der` format)
- Variables named `n`, `e`, `d`, `p`, `q`, `c`, `m`
- Modular exponentiation challenges
- Multiple ciphertexts with related keys
- Small or unusual RSA parameters
- Custom RSA implementations

## Quick Decision Tree

**Step 1**: Check factordb.com for n → If factored, compute d and decrypt ✓

**Step 2**: Run RsaCtfTool → Automates 30+ attacks in minutes

**Step 3**: Manual attack selection:
```
├─ Small n (< 1024 bits)? → Trial division, Pollard's rho
├─ e = 3 or e = 5? → Low exponent attack / Hastad broadcast
├─ e > n^0.5? → Wiener's attack (small d)
├─ Multiple (n, e, c) pairs?
│  ├─ Same n, different e → Common modulus attack
│  ├─ Same e, different n → Hastad broadcast / common prime
│  └─ Related messages → Franklin-Reiter attack
└─ Padding present? → Padding oracle / Bleichenbacher attack
```

## Essential Tools

### RsaCtfTool (Automated Attacks)
```bash
# Install
git clone https://github.com/RsaCtfTool/RsaCtfTool.git && cd RsaCtfTool
pip3 install -r requirements.txt

# Basic usage
python3 RsaCtfTool.py --publickey pubkey.pem --uncipherfile flag.enc
python3 RsaCtfTool.py -n <n> -e <e> --uncipher <c>
python3 RsaCtfTool.py -n <n> -e <e> --attack wiener,fermat,factordb
```

### FactorDB (Check First!)
```python
# Always check factordb.com first for any RSA challenge
# Visit: http://factordb.com/index.php?query=<your_n>
# Or use API (see scripts/rsa_factorization.py)
```

### SageMath (Advanced Attacks)
```bash
# For Wiener's attack, Coppersmith, lattice reduction
sage wiener_attack.sage
```

## Common RSA CTF Patterns

### Pattern 1: Small Modulus (factordb)
```python
# n is already factored in factordb
# Most common beginner RSA challenge
# See scripts/rsa_factorization.py for API usage
```

### Pattern 2: Low Public Exponent (e=3)
```python
# If m^e < n, just take eth root
from gmpy2 import iroot
m, exact = iroot(c, 3)
if exact:
    flag = long_to_bytes(int(m))
# See scripts/small_exponent_attack.py
```

### Pattern 3: Wiener's Attack
```python
# When d < (1/3) * n^0.25
# Use continued fractions of e/n
# See scripts/wiener_attack.sage
```

### Pattern 4: Common Modulus
```python
# Same message, same n, different e1, e2
# Use Extended Euclidean Algorithm
# See scripts/common_modulus_attack.py
```

## Progressive Reference Structure

### Level 1: Theory (Start Here)
- **[references/theory.md](references/theory.md)** - RSA mathematics, key generation, security assumptions
- **[references/mathematical_background.md](references/mathematical_background.md)** - Number theory prerequisites

### Level 2: Practical Attacks
- **[references/attack_categories.md](references/attack_categories.md)** - Complete taxonomy of RSA attacks
- **[references/techniques.md](references/techniques.md)** - Step-by-step methodology for each attack type
- **[references/tools.md](references/tools.md)** - Detailed tool usage and automation strategies

### Level 3: Implementation
- **[scripts/rsa_factorization.py](scripts/rsa_factorization.py)** - Factorization implementations (factordb, Fermat, Pollard)
- **[scripts/wiener_attack.sage](scripts/wiener_attack.sage)** - Wiener's attack implementation
- **[scripts/small_exponent_attack.py](scripts/small_exponent_attack.py)** - Low e and Hastad broadcast
- **[scripts/common_modulus_attack.py](scripts/common_modulus_attack.py)** - Common modulus attack

### Level 4: Real Examples
- **[references/writeups.md](references/writeups.md)** - Curated writeups from ASIS, CSAW, PlaidCTF, Google CTF

## Typical CTF Workflow

### Step 1: Reconnaissance
```python
# Extract and analyze parameters
n = ...  # Modulus
e = ...  # Public exponent
c = ...  # Ciphertext

print(f"n bit length: {n.bit_length()}")  # Typical: 1024, 2048, 4096
print(f"e value: {e}")                     # Common: 3, 65537

# Red flags
if e <= 5: print("⚠️ Low exponent attack possible")
if e > n: print("⚠️ Unusual - check for typos")
if n.bit_length() < 512: print("⚠️ Small n - try factorization")
```

### Step 2: Automated Tools
```bash
# Try automated attacks first (70% success rate on CTF challenges)
python3 RsaCtfTool.py -n <n> -e <e> --uncipher <c>

# Check factordb (often the intended solution)
curl "http://factordb.com/api?query=<n>"
```

### Step 3: Manual Attack
If automation fails, use decision tree → Select appropriate attack → Implement using provided scripts

### Step 4: Decrypt and Recover Flag
```python
from Crypto.Util.number import long_to_bytes

# After computing private key d
m = pow(c, d, n)
flag = long_to_bytes(m)
print(flag.decode())

# Handle encoding issues
# - Strip null bytes: flag.strip(b'\\x00')
# - Try different encodings: .decode('utf-8'), .decode('latin-1')
```

## Attack Complexity Reference

| Attack | Conditions | Complexity | Typical Success Rate |
|--------|-----------|------------|---------------------|
| Factordb lookup | Any n | O(1) | Very High (60%) |
| Trial division | n < 2^64 | O(√n) | High |
| Fermat | \|p-q\| small | O(\|p-q\|) | Very High |
| Pollard rho | General | O(n^0.25) | Medium |
| Wiener | d < n^0.25 | O(log n) | Very High |
| Low exp (e=3) | m^e < n | O(1) | Very High |
| Hastad | e ciphertexts | O(e) | Very High |
| Common modulus | gcd(e1,e2)=1 | O(log e) | Very High |

## Common Pitfalls

### Pitfall 1: Wrong modular exponentiation
```python
# ❌ Wrong (slow and may overflow in other languages)
c = (m ** e) % n

# ✅ Correct
c = pow(m, e, n)  # Built-in modular exponentiation
```

### Pitfall 2: Incorrect phi calculation
```python
# ✅ Correct
phi = (p - 1) * (q - 1)  # For two primes

# ❌ Common mistake
phi = (p * q) - 1  # This is wrong!
```

### Pitfall 3: Forgetting to check factordb
```python
# Always check factordb.com FIRST
# Many CTF challenges use pre-factored "interesting" numbers
# This is often the intended solution path
```

### Pitfall 4: Message encoding issues
```python
# After decryption, flag might need additional decoding
m = pow(c, d, n)
flag = long_to_bytes(m)

# Try these if flag looks wrong:
# 1. Strip padding: flag.strip(b'\\x00')
# 2. Different encoding: flag.hex(), base64.b64decode(flag)
# 3. Further decryption: might be double-encrypted
```

## Challenge Difficulty Guide

### Beginner (< 30 min)
- Small n in factordb
- e=3 with m^3 < n
- Given p and q directly
- Common modulus with gcd(e1,e2)=1

### Intermediate (30-60 min)
- Wiener's attack (large e, small d)
- Fermat factorization (close primes)
- Hastad broadcast attack
- Multi-prime RSA variants

### Advanced (1-3 hours)
- Boneh-Durfee attack
- Coppersmith short pad
- LSB/MSB oracle attacks
- Franklin-Reiter related messages

### Expert (3+ hours)
- Complex multi-step attacks
- Novel implementation vulnerabilities
- Side-channel analysis
- Custom attack combinations

## Python Template

```python
#!/usr/bin/env python3
from Crypto.Util.number import long_to_bytes, inverse
from math import gcd

# Challenge parameters
n = ...
e = ...
c = ...

# Method 1: If you have p and q
def solve_with_factors(e, p, q, c):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = inverse(e, phi)
    m = pow(c, d, n)
    return long_to_bytes(m)

# Method 2: If you factored n
p, q = factor_n(n)  # Use scripts/rsa_factorization.py
flag = solve_with_factors(e, p, q, c)
print(flag.decode())
```

## Integration with CTF Workflow

1. **Identify RSA**: Look for n, e, c parameters or .pem files
2. **Extract values**: From source code, network traffic, or files
3. **Check factordb**: Always first step for any RSA
4. **Run RsaCtfTool**: Automated attack attempts
5. **Manual attack**: Use decision tree if automation fails
6. **Validate**: Check flag format matches expected pattern
7. **Document**: Update skill with new techniques if discovered

## Key Principles

> **Remember**: In CTF RSA challenges, you're **not** breaking RSA itself - you're exploiting poor parameter choices, implementation mistakes, or mathematical relationships.

**Success Strategy**:
1. **Automate first** - RsaCtfTool, factordb solve 70%+ of challenges
2. **Check patterns** - Most CTFs reuse common weaknesses
3. **Start simple** - Try easiest attacks before complex ones
4. **Verify results** - Ensure flag matches expected format

---

**Quick Navigation**:
- Attack Categories: [references/attack_categories.md](references/attack_categories.md)
- Techniques Guide: [references/techniques.md](references/techniques.md)
- Tools Reference: [references/tools.md](references/tools.md)
- Theory Deep Dive: [references/theory.md](references/theory.md)
- Working Scripts: [scripts/](scripts/)
- CTF Examples: [references/writeups.md](references/writeups.md)
