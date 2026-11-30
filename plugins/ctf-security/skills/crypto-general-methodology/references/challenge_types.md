# CTF Cryptography Challenge Types

Comprehensive taxonomy of crypto challenge categories with identification tips and attack approaches.

## Overview

CTF crypto challenges fall into distinct categories, each with characteristic patterns and vulnerabilities. Quick identification of challenge type enables faster solution path selection.

---

## Category A: RSA Encryption (Asymmetric - Modern)

### Identification

**Indicators**:
- Challenge title mentions "RSA", "public key", "asymmetric"
- Provided files: `public.pem`, `private.pem`, or parameters (n, e, c)
- Very large numbers (1024-4096 bits typical)
- Ciphertext length matches key size

**Key Components**:
- **n** (modulus): Product of two large primes p and q
- **e** (public exponent): Usually 65537, but can be small (3, 5) or custom
- **d** (private exponent): Secret, derived from p, q, e
- **c** (ciphertext): Encrypted message, c = m^e mod n
- **φ(n)** (Euler's totient): (p-1)(q-1), needed to compute d

### Common Vulnerabilities

#### 1. Small Modulus n
- **Weakness**: n can be directly factored
- **Attack**: Use factorization algorithms (trial division, Pollard's rho)
- **Tool**: factordb.com, RsaCtfTool
- **Threshold**: n < 512 bits is vulnerable

#### 2. Known Factorization of n
- **Weakness**: n is already factored in public databases
- **Attack**: Look up n on factordb
- **Recovery**: Compute φ(n) = (p-1)(q-1), then d = e^(-1) mod φ(n)
- **Note**: **Always check factordb first** for any RSA challenge

#### 3. Low Public Exponent (Small e)
- **Weakness**: If message m is small and e is small, m^e < n (no modular reduction)
- **Attack**: Take eth root of c directly (no modulo)
- **Common**: e = 3 with small plaintext
- **Recovery**: m = c^(1/e) using integer root extraction

**Example**:
```python
import gmpy2
# If e=3 and m^3 < n
m = gmpy2.iroot(c, 3)[0]
```

#### 4. Small Private Exponent (Wiener's Attack)
- **Weakness**: If d < n^(1/4)/3, can be recovered via continued fractions
- **Attack**: Wiener's attack using e/n expansion
- **Tool**: RsaCtfTool with `--attack wiener`, or custom SageMath script
- **Condition**: d < n^0.292 approximately

#### 5. Close Primes p and q (Fermat's Factorization)
- **Weakness**: If |p - q| is small, n can be factored quickly
- **Attack**: Fermat's factorization method
- **Tool**: RsaCtfTool with `--attack fermat`
- **Speed**: Very fast when p and q are close

#### 6. Common Modulus Attack
- **Weakness**: Same message encrypted with same n but different e values
- **Attack**: Use Extended Euclidean Algorithm to combine ciphertexts
- **Requirement**: gcd(e1, e2) = 1
- **Recovery**: m = c1^a * c2^b mod n where a*e1 + b*e2 = 1

#### 7. Hastad's Broadcast Attack
- **Weakness**: Same message sent to multiple recipients (different n, same e)
- **Attack**: Chinese Remainder Theorem + eth root
- **Requirement**: At least e different (n, c) pairs
- **Common**: e = 3 with 3 ciphertexts

#### 8. Misused Padding / Textbook RSA
- **Weakness**: No PKCS#1 padding, raw RSA operations
- **Attack**: Various attacks (multiplicative property, chosen ciphertext)
- **Note**: Real RSA always uses padding; absence indicates CTF challenge

#### 9. CRT Parameter Leakage
- **Weakness**: CRT parameters (dP, dQ, qInv) are leaked
- **Attack**: Recover p and q from CRT parameters
- **Rare**: Less common but high impact when present

### Attack Priority for RSA

```
1. Check factordb.com (5 seconds)
   └─> If factored: compute d, decrypt ✓

2. Run RsaCtfTool automated attacks (1-5 minutes)
   └─> If successful: extract flag ✓

3. Analyze parameters for specific weaknesses:
   ├─> Small e + small m? Try direct root
   ├─> Multiple ciphertexts? Check broadcast/common modulus
   ├─> e close to n? Try Wiener's attack
   └─> Other patterns? Research specific attack

4. Custom SageMath implementation (advanced attacks)
```

---

## Category B: AES / Block Ciphers (Symmetric - Modern)

### Identification

**Indicators**:
- Challenge mentions "AES", "block cipher", "ECB", "CBC"
- Ciphertext length is multiple of 16 bytes (128 bits)
- Hex representation shows regular structure
- IV (Initialization Vector) provided or mentioned

**Characteristics**:
- **Block size**: 128 bits (16 bytes) always for AES
- **Key sizes**: 128, 192, or 256 bits
- **Modes**: ECB, CBC, CTR, OFB, CFB, GCM

### Common Vulnerabilities by Mode

#### ECB Mode (Electronic Codebook)

**Weakness**: Identical plaintext blocks → identical ciphertext blocks

**Visual Pattern**:
- Encrypted images show recognizable patterns
- Repeating ciphertext blocks visible

**Attacks**:
1. **Pattern Recognition**: Identify repeated blocks, infer structure
2. **ECB Oracle**: Submit chosen plaintexts, observe ciphertext patterns
3. **Block Reordering**: Rearrange ciphertext blocks to manipulate plaintext

**Indicators**:
```python
# Check for repeated 16-byte blocks
blocks = [ciphertext[i:i+16] for i in range(0, len(ciphertext), 16)]
if len(blocks) != len(set(blocks)):  # Repeated blocks found
    print("Likely ECB mode")
```

#### CBC Mode (Cipher Block Chaining)

**Weaknesses**:
- **IV reuse**: Same IV with different messages leaks information
- **Predictable IV**: IV can be predicted for future encryptions
- **Padding Oracle**: Server behavior differs on padding errors

**Attacks**:
1. **Padding Oracle Attack**: Byte-by-byte decryption via error responses
   - Application returns different errors for padding vs. other failures
   - Automate with padding oracle attack scripts
   - Can decrypt without knowing the key

2. **IV Manipulation**: XOR properties allow bit flipping
   - Modify IV to change first plaintext block
   - Useful for authentication bypass, SQL injection

3. **Bit Flipping Attack**:
   ```python
   # To flip bit in plaintext block i, flip corresponding bit in ciphertext block i-1
   modified_ciphertext = flip_bit(ciphertext_block[i-1], bit_position)
   # Decryption will have flipped bit in block i
   ```

#### CTR Mode (Counter Mode)

**Weaknesses**:
- **Nonce/Counter Reuse**: Keystream reuse allows XOR attacks
- Acts like stream cipher, vulnerable to known-plaintext

**Attack**:
- If counter reused: C1 ⊕ C2 = P1 ⊕ P2 (XOR two ciphertexts)
- Known plaintext reveals keystream

### General Block Cipher Attacks

#### Weak Key Derivation
- **Weakness**: Password-based key with weak KDF
- **Attack**: Brute force password space with wordlists
- **Tool**: Hashcat, John the Ripper

#### Key/IV Reuse
- **Weakness**: Same key/IV pair used multiple times
- **Attack**: Crib dragging, differential cryptanalysis

#### Short Keys
- **Weakness**: Key space too small (64-bit keys)
- **Attack**: Brute force key space

### Attack Priority for AES

```
1. Identify mode (ECB, CBC, CTR, etc.)
   └─> Look for mode indicators in code/description

2. Mode-specific checks:
   ├─> ECB: Check for repeated blocks
   ├─> CBC: Look for padding oracle (different errors)
   └─> CTR: Check for nonce reuse

3. Analyze key derivation:
   └─> Password-based? Try dictionary attack

4. Implement mode-specific attack:
   └─> ECB oracle, padding oracle, bit flipping, etc.
```

---

## Category C: Classical Ciphers (Historical)

### Identification

**Indicators**:
- Ciphertext contains only letters (A-Z, possibly lowercase)
- No numbers or special characters (or limited set)
- Challenge mentions "ancient", "historical", "classical"
- Length similar to plaintext (not expanded like modern crypto)

### Types and Attacks

#### Caesar Cipher / ROT-N

**Characteristics**: Fixed shift of all letters

**Attack**: Brute force all 25 possible shifts
```python
for shift in range(26):
    plaintext = ''.join(chr((ord(c) - ord('A') + shift) % 26 + ord('A')) for c in ciphertext)
    if "FLAG" in plaintext or readable(plaintext):
        return plaintext
```

**Tool**: dCode Caesar cipher solver

#### Vigenère Cipher

**Characteristics**: Repeating key, polyalphabetic substitution

**Attacks**:
1. **Kasiski Examination**: Find key length
   - Look for repeated sequences in ciphertext
   - Distance between repeats often multiple of key length

2. **Index of Coincidence**: Statistical key length detection
   - Test different key lengths
   - Correct length shows higher IC

3. **Frequency Analysis**: Once key length known
   - Split into Caesar-shifted groups
   - Solve each Caesar shift independently

**Tools**: dCode Vigenère solver (automatic)

#### Substitution Cipher (Monoalphabetic)

**Characteristics**: Each letter maps to one other letter consistently

**Attack**: Frequency analysis
1. Count letter frequencies in ciphertext
2. Match to expected English frequencies (E, T, A, O, I, N most common)
3. Look for common words (THE, AND, OF)
4. Iteratively deduce mapping

**Tool**: dCode substitution cipher solver with automatic solving

#### Transposition Cipher

**Characteristics**: Letters rearranged, not substituted

**Attacks**:
- **Rail Fence**: Try different numbers of rails
- **Columnar**: Try different column counts
- **General**: Look for anagrams, pattern recognition

**Tool**: dCode transposition cipher solvers

### Attack Priority for Classical Ciphers

```
1. Use dCode Cipher Identifier
   └─> Automatic detection based on patterns

2. Try top 3 suggested ciphers
   └─> Use cipher-specific auto-solvers

3. Frequency analysis (if substitution suspected)
   └─> Match to English letter frequencies

4. Manual analysis with domain knowledge
   └─> Look for recognizable words or patterns
```

---

## Category D: PRNG / Randomness (Pseudorandom Number Generators)

### Identification

**Indicators**:
- Challenge provides source code using `random` module
- Keywords: "random", "seed", "PRNG", "generator"
- Encryption uses "random" values
- Server generates "random" tokens/keys

### Common Weaknesses

#### 1. Weak Seed (Timestamp-Based)

**Weakness**: Seed derived from timestamp at known time
```python
import random
random.seed(int(time.time()))  # Predictable!
```

**Attack**: Brute force seed space
```python
for seed in range(challenge_time - 3600, challenge_time + 3600):
    random.seed(seed)
    if random.randint(0, 1000) == observed_value:
        # Found seed, can now predict all future/past values
```

#### 2. Non-Cryptographic PRNG

**Weakness**: Python's `random.Random` (MT19937) is predictable

**Attack**: State recovery from 624 outputs
```python
from randcrack import RandCrack
rc = RandCrack()
for i in range(624):
    rc.submit(observed_32bit_output[i])
# Now can predict all future outputs
```

#### 3. Linear Congruential Generator (LCG)

**Weakness**: Simple formula X_{n+1} = (aX_n + c) mod m

**Attack**: Recover parameters a, c, m from outputs
- Use lattice reduction techniques
- Solve linear equations if enough outputs observed

#### 4. Small State Space

**Weakness**: PRNG state is small enough to brute force

**Attack**: Enumerate all possible states, match to observations

### Attack Priority for PRNG

```
1. Identify PRNG type (check source code)
   └─> Python random, LCG, custom, etc.

2. Check seed derivation:
   └─> Time-based? Brute force timestamp range

3. Collect outputs:
   └─> MT19937? Need 624 outputs for state recovery

4. Implement state recovery:
   └─> Use randcrack, custom scripts, z3 solver
```

---

## Category E: Zero-Knowledge Proofs & Protocols

### Identification

**Indicators**:
- Challenge mentions "zero-knowledge", "ZK", "proof"
- Protocol-based challenges (authentication, identification)
- Commitment schemes, challenge-response protocols

### Common Weaknesses

#### Protocol Implementation Flaws
- **Replay Attacks**: Reuse previous valid proofs
- **Man-in-the-Middle**: Intercept and modify protocol messages
- **Information Leakage**: Protocol reveals more than intended

#### Mathematical Exploits
- **Discrete Logarithm Problems**: Weak parameters
- **Commitment Scheme Weaknesses**: Ability to forge commitments
- **Side-Channel Timing**: Protocol timing reveals information

### Attack Approach

```
1. Understand protocol flow
   └─> Map out message exchanges

2. Identify what knowledge is "proven"
   └─> What should remain secret?

3. Look for implementation deviations
   └─> Compare to standard protocols

4. Test for replay attacks
   └─> Reuse old messages/proofs

5. Mathematical analysis
   └─> Check parameter sizes, relationships
```

---

## Category F: Hash Functions & MACs

### Identification

**Indicators**:
- Fixed-length outputs (32 bytes for SHA-256, 16 for MD5)
- Challenge mentions "hash", "digest", "MAC", "HMAC"
- Integrity verification schemes

### Common Vulnerabilities

#### Weak Hash Algorithms
- **MD5**: Collision attacks practical
- **SHA-1**: Collision attacks possible (expensive but feasible)
- **Attack**: Generate collisions to bypass integrity checks

#### Length Extension Attacks
- **Vulnerable**: MD5, SHA-1, SHA-256 (Merkle-Damgård construction)
- **Attack**: Extend hash without knowing original message
- **Common**: Hash(secret || message) used as MAC

```python
# Can compute Hash(secret || message || extension) without knowing secret
```

#### Weak MAC Constructions
- **Weakness**: Hash(message || key) instead of HMAC
- **Attack**: Length extension or collision attacks

### Attack Approach

```
1. Identify hash algorithm
   └─> Check output length, format

2. Check for known weaknesses:
   ├─> MD5/SHA-1? Consider collision attacks
   ├─> Merkle-Damgård? Check length extension
   └─> Custom MAC? Analyze construction

3. Look for implementation flaws
   └─> Improper usage, weak compositions
```

---

## Quick Challenge Identification Flowchart

```
┌─ Large numbers (1024+ bits), mentions "public key", n/e/c provided?
│  └─> RSA Challenge
│
├─ Ciphertext length multiple of 16, mentions "AES", "block cipher", "ECB/CBC"?
│  └─> Block Cipher Challenge
│
├─ Only letters, no numbers, challenge mentions "classical", "historical"?
│  └─> Classical Cipher Challenge
│
├─ Source code with random.*, seed-based operations?
│  └─> PRNG Challenge
│
├─ Fixed-length output (32/16 bytes), mentions "hash", "MAC", "digest"?
│  └─> Hash Function Challenge
│
├─ Protocol interactions, "zero-knowledge", "authentication", "proof"?
│  └─> Protocol/ZK Challenge
│
└─ Custom encryption scheme, provided source code?
   └─> Custom Crypto Challenge (analyze implementation)
```

---

## Cross-Category Patterns

### Pattern: Multi-Stage Challenges
- Solve initial cipher to reveal next challenge
- Each stage may be different category
- **Approach**: Solve iteratively, document each stage

### Pattern: Hybrid Weaknesses
- Multiple crypto systems used together
- **Weakness**: Chain is only as strong as weakest link
- **Approach**: Analyze each component independently

### Pattern: Intentional Hints
- Variable names, comments, challenge titles contain clues
- Author guides toward intended solution
- **Approach**: Read everything carefully, including metadata

---

## Remember

- **Quick identification saves time** - Use indicators to categorize fast
- **Each category has standard attacks** - Learn the common patterns
- **Automate when possible** - Use existing tools before custom code
- **Document your analysis** - Track which approaches you've tried

Most challenges fall clearly into one category. Hybrid challenges exist but are less common. Start with category identification, then apply category-specific attacks systematically.
