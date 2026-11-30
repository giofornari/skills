# CTF Cryptography Challenge Workflow

A systematic 6-step methodology for solving crypto CTF challenges.

## Overview

This workflow provides a proven approach for attacking cryptography challenges in CTF competitions. Follow these steps sequentially, iterating as needed when initial approaches fail.

## The 6-Step Process

### Step 1: Gather Information

**Objective**: Collect all available data and understand what you're working with.

**Actions**:
- Read the challenge description carefully (every word matters)
- Identify the type of cryptography mentioned or implied
- Download and organize all provided files:
  - Ciphertexts (.txt, .enc, .bin)
  - Source code (Python, C, JavaScript)
  - Public keys, certificates, or key material
  - Challenge servers or endpoints
  - Hints or additional notes
- Note the flag format (CTF{...}, flag{...}, CCIT{...})
- Check point value and solve count (difficulty indicators)

**Key Questions**:
- What crypto primitive is explicitly mentioned?
- What files are provided?
- Can I interact with a server?
- Are there any constraints or special conditions?

---

### Step 2: Understand the Cryptosystem

**Objective**: Determine exactly which cryptographic algorithm is in use and how it's implemented.

**Actions**:
- **If source code provided**: Read it thoroughly
  - Identify the encryption/decryption functions
  - Note any custom implementations or modifications
  - Look for non-standard parameter choices
  - Check for comments or debug code
- **If no source code**: Analyze the ciphertext
  - Check file format and structure
  - Examine length (suggests block cipher, stream cipher, etc.)
  - Look for recognizable patterns or headers
- **Understand the mathematical foundation**:
  - For RSA: Identify n, e, d (which are given?)
  - For AES: Identify mode, key size, IV usage
  - For classical: Identify cipher type via pattern analysis
- Use online tools for quick identification:
  - CyberChef for encoding detection
  - dCode cipher identifier for classical ciphers

**Common Indicators**:
- Large numbers (1024+ bits) → Likely RSA
- Hex strings of specific lengths (32 bytes = 256 bits) → Likely AES-256
- Repeating patterns → ECB mode or XOR with short key
- Only letters, no numbers → Classical substitution cipher

---

### Step 3: Identify Weaknesses

**Objective**: Find the vulnerability that makes the challenge solvable.

**Key Principle**: CTF challenges exploit **implementation flaws**, not theoretical breaks of strong algorithms. Look for:

**Implementation Vulnerabilities**:
- Misuse of cryptographic primitives (ECB mode for images)
- Missing or improper padding
- Weak random number generation (timestamp seeds, non-crypto PRNGs)
- Key/IV reuse across multiple encryptions
- Information leakage via error messages
- Side-channel vulnerabilities (timing differences)

**Mathematical Weaknesses**:
- Small parameters (small RSA exponents, small primes)
- Special relationships between parameters (p and q close together)
- Insufficient key size for modern standards
- Multiple messages with related keys

**Known Attack Opportunities**:

| Crypto System | Common Weaknesses to Check |
|---------------|---------------------------|
| **RSA** | Small e, small d, known n factorization, common modulus, close p/q |
| **AES/Block Ciphers** | ECB patterns, CBC padding oracle, IV reuse, weak key derivation |
| **Classical** | Frequency analysis, short key length, pattern recognition |
| **PRNG** | Predictable seeds, observable state, non-crypto algorithms |
| **Hashing** | Weak algorithms (MD5, SHA-1), length extension, collision attacks |

**Quick Wins to Check First**:
1. Is it just encoded? (Try Base64, hex decode in CyberChef)
2. RSA with known n? (Check factordb.com)
3. Classical cipher? (Use dCode auto-detect)
4. Provided source has obvious bugs? (Logic errors, test modes)

---

### Step 4: Develop a Strategy

**Objective**: Plan your attack approach based on identified weaknesses.

**Decision Framework**:

1. **Can automated tools solve it?**
   - RsaCtfTool for RSA challenges
   - dCode solvers for classical ciphers
   - Try these first - they're fast

2. **Is it a known attack pattern?**
   - Match weakness to standard attack (Wiener's, Fermat's, padding oracle)
   - Search for existing implementations or papers

3. **Do I need custom code?**
   - Calculate what information I can derive
   - Determine what unknowns I need to solve for
   - Plan the mathematical approach

4. **Multiple attack vectors?**
   - List all possible approaches
   - Start with simplest/fastest
   - Keep alternatives ready if first fails

**Strategy Examples**:

- **RSA with small e=3 and small message**: Try cube root attack (no modular reduction)
- **AES-ECB with oracle**: Build known-plaintext/ciphertext pairs, exploit patterns
- **Vigenère cipher**: Use Kasiski examination to find key length, then frequency analysis
- **PRNG with timestamp seed**: Brute force seed space around challenge release time
- **Padding oracle**: Automated byte-by-byte decryption using error responses

---

### Step 5: Implement the Attack

**Objective**: Execute your strategy programmatically and recover the flag or key.

**Implementation Workflow**:

1. **Start with existing tools**:
   ```bash
   # RSA automated attack
   python3 RsaCtfTool.py --publickey public.pem --uncipherfile encrypted.txt

   # Classical cipher (dCode online)
   # Upload ciphertext, try auto-solver
   ```

2. **Write custom scripts when needed**:
   - Use Python for most implementations
   - Use SageMath for complex number theory (RSA attacks, DLP)
   - Use z3 for constraint solving (custom schemes)

3. **Verify at each step**:
   - Print intermediate results
   - Check mathematical invariants
   - Validate partial solutions

4. **Iterate if needed**:
   - If attack fails, revisit Step 3 (identify different weakness)
   - Check for errors in understanding or implementation
   - Try alternative approaches from Step 4

**Common Python Libraries**:
```python
from Crypto.Util.number import *  # getPrime, inverse, GCD, etc.
from Crypto.Cipher import AES     # AES operations
import gmpy2                       # Fast arbitrary precision math
from sympy import *                # Symbolic mathematics
```

**SageMath for Advanced Attacks**:
```python
# Wiener's attack, Coppersmith's method, lattice reduction
# Use when attack requires advanced algebra
```

**Debugging Tips**:
- Start with small test cases if possible
- Use assertions to catch errors early
- Compare your implementation to reference code
- Check endianness, encoding, padding assumptions

---

### Step 6: Extract the Flag

**Objective**: Obtain the final flag string from your attack results.

**Common Flag Formats**:
- `CTF{...}` - Generic CTF format
- `flag{...}` - Common alternative
- `CCIT{...}` - CCIT competitions
- Challenge-specific formats (check description)

**Extraction Methods**:

1. **Direct decryption**: Plaintext contains flag
   ```python
   plaintext = decrypt(ciphertext, recovered_key)
   print(plaintext)  # Flag is visible in output
   ```

2. **Key recovery**: Flag is the key itself
   ```python
   flag = "CTF{" + hex(recovered_key) + "}"
   ```

3. **Multi-stage**: Decryption reveals another ciphertext
   - Recursively apply attacks
   - Follow breadcrumbs through multiple layers

4. **Encoding transformations**: Flag needs format conversion
   ```python
   # Binary to text, hex to ASCII, Base64 decode, etc.
   flag = bytes.fromhex(result).decode()
   ```

**Validation**:
- Check flag format matches expectation
- Ensure flag makes sense (readable text, correct length)
- Submit to platform and verify acceptance
- If rejected, double-check extraction logic

**When Flag Doesn't Appear**:
- Check for multiple encoding layers (Base64 wrapped in hex, etc.)
- Look in different locations (filename, metadata, server response)
- Verify complete decryption (partial success might need continuation)
- Re-examine challenge description for hints about flag location

---

## Key Principles for Success

### 1. Approach Methodically
- Don't skip steps or jump to conclusions
- Document your findings as you go
- Keep organized notes and scripts

### 2. Think Critically
- Question assumptions about how crypto is implemented
- Consider why the challenge author made specific choices
- Look for intentional hints in variable names, comments

### 3. Experiment and Iterate
- Test hypotheses with quick experiments
- Learn from failed approaches
- Pivot strategies when stuck

### 4. Leverage Community Knowledge
- Search for similar challenges online
- Read writeups after solving to learn new techniques
- Share knowledge with teammates

### 5. Build a Toolkit
- Maintain scripts for common attacks
- Save useful code snippets
- Organize reference materials

---

## Workflow Summary (Quick Reference)

```
┌─────────────────────────────────────────────────────────┐
│ 1. GATHER → Collect all data, understand requirements  │
├─────────────────────────────────────────────────────────┤
│ 2. UNDERSTAND → Identify algorithm and implementation  │
├─────────────────────────────────────────────────────────┤
│ 3. IDENTIFY → Find weaknesses and vulnerabilities      │
├─────────────────────────────────────────────────────────┤
│ 4. STRATEGIZE → Plan attack approach and alternatives  │
├─────────────────────────────────────────────────────────┤
│ 5. IMPLEMENT → Execute attack, verify, iterate         │
├─────────────────────────────────────────────────────────┤
│ 6. EXTRACT → Recover flag and validate submission      │
└─────────────────────────────────────────────────────────┘
```

**Remember**: Most CTF crypto challenges are solvable within minutes to hours with the right approach. If stuck for too long, revisit earlier steps - you may have misunderstood the vulnerability or overlooked a crucial detail.
