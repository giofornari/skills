# Common Tricks and Patterns in CTF Cryptography

Cross-category tricks, shortcuts, and patterns that appear repeatedly across different types of crypto challenges.

## Overview

While each cipher category has specific attacks, certain **meta-patterns** appear across CTF crypto challenges regardless of the underlying algorithm. Recognizing these patterns accelerates solving and prevents time-wasting dead ends.

---

## Universal Patterns

### Pattern 1: Implementation Over Algorithm

**The Trick**: CTF challenges almost NEVER require breaking the cryptographic algorithm itself. Instead, they exploit **implementation flaws** or **parameter weaknesses**.

**Why This Matters**:
- Don't try to break AES-256 mathematically (it's secure)
- Look for how AES is **misused** (ECB mode, key reuse, weak KDF)
- Focus on the **gap between theory and practice**

**Examples**:
- RSA challenge: Not breaking RSA, but exploiting small exponents or weak key generation
- AES challenge: Not breaking AES, but exploiting ECB patterns or padding oracles
- Hash challenge: Not breaking SHA-256, but exploiting length extension or weak MACs

**Action Item**: Always analyze the **implementation details** provided in source code or challenge description, not just the algorithm name.

---

### Pattern 2: Mathematical Relationships

**The Trick**: Multiple provided values have mathematical relationships that can be exploited to recover secrets.

**Common Scenarios**:

#### Scenario A: Shared Parameters
```python
# Multiple RSA keys sharing a prime
n1 = p * q1
n2 = p * q2
# Attack: GCD(n1, n2) = p
p = gcd(n1, n2)
```

#### Scenario B: Related Messages
```python
# Same message encrypted with related keys
c1 = pow(m, e1, n)
c2 = pow(m, e2, n)
# Attack: Common modulus, use Extended Euclidean Algorithm
```

#### Scenario C: Equation Systems
```python
# Multiple equations, fewer unknowns
# Example: Multiple XOR operations with shared key
c1 = p1 ⊕ key
c2 = p2 ⊕ key
# Attack: c1 ⊕ c2 = p1 ⊕ p2 (XOR ciphertexts eliminate key)
```

**Key Concepts to Master**:
- **GCD** (Greatest Common Divisor): Find shared factors
- **Extended Euclidean Algorithm**: Solve a*x + b*y = gcd(a,b)
- **Chinese Remainder Theorem**: Combine congruences
- **XOR properties**: a ⊕ b ⊕ a = b

**Action Item**: When multiple values are provided, write down equations relating them. Often, the solution involves solving this system.

---

### Pattern 3: Information Leakage (Side Channels)

**The Trick**: The challenge leaks information through channels other than the ciphertext itself.

**Common Side Channels**:

#### Error Messages
```python
# Padding oracle example
try:
    decrypt_and_validate_padding(ciphertext)
    return "Decryption successful"
except InvalidPaddingError:
    return "Invalid padding"      # LEAK!
except InvalidDataError:
    return "Invalid data format"  # Different error!

# Attack: Distinguish padding errors to decrypt byte-by-byte
```

#### Timing Differences
```python
# Timing attack example
def check_password(input_password, real_password):
    for i in range(len(real_password)):
        if input_password[i] != real_password[i]:
            return False  # Returns immediately - LEAK!
        time.sleep(0.01)  # Artificial delay per correct character
    return True

# Attack: Measure response times to deduce password character-by-character
```

#### Behavioral Differences
- Different HTTP status codes (200 vs 400 vs 500)
- Different response lengths
- Different computation patterns (success/failure paths)

**Action Item**: When interacting with a challenge server, carefully observe ALL aspects of the response, not just the main output.

---

### Pattern 4: Small Parameter Spaces

**The Trick**: Parameters that seem large are actually brute-forceable due to hidden constraints.

**Common Scenarios**:

#### Timestamp-Based Seeds
```python
# Challenge released at known time
random.seed(int(time.time()))  # Seed space is ~3600 seconds

# Attack
for timestamp in range(challenge_time - 3600, challenge_time + 3600):
    random.seed(timestamp)
    if random.randint(0, 1000000) == observed_output:
        print(f"Found seed: {timestamp}")
```

#### Low-Entropy Keys
```python
# "Random" key from limited character set
key = ''.join(random.choice('ABCDEF0123456789') for _ in range(8))
# Key space: 16^8 ≈ 4 billion (brute-forceable)
```

#### Small RSA Exponents
```python
# e = 3, small message m
# If m^3 < n, then c = m^3 (no modular reduction)
m = gmpy2.iroot(c, 3)[0]  # Direct eth root
```

#### Weak Password Spaces
```python
# Password is "common word + 2 digits"
# Attack: Try rockyou.txt wordlist + 00-99
```

**Action Item**: Question assumptions about "large" spaces. Calculate actual entropy and consider brute force viability.

---

### Pattern 5: Known Plaintext/Ciphertext Pairs

**The Trick**: Challenge provides or allows generation of known plaintext-ciphertext pairs.

**Exploitation Methods**:

#### Direct Key Recovery
```python
# XOR cipher
plaintext = b"known"
ciphertext = b"\x12\x34\x56\x78\x9a"
key = xor(plaintext, ciphertext)  # Recover key directly
```

#### Pattern Analysis
```python
# ECB mode oracle
# Encrypt chosen plaintexts, observe patterns
plaintext_1 = b"A" * 16
ciphertext_1 = encrypt_oracle(plaintext_1)
# Build lookup table of plaintext → ciphertext blocks
```

#### Differential Cryptanalysis
```python
# Observe how plaintext differences affect ciphertext
diff_plain = p1 ⊕ p2
diff_cipher = c1 ⊕ c2
# Analyze relationships to recover key
```

**Action Item**: If you can interact with an encryption oracle, generate strategic plaintext-ciphertext pairs to maximum information gain.

---

### Pattern 6: Reuse Vulnerabilities

**The Trick**: Cryptographic material (keys, IVs, nonces) is reused when it should be unique.

**Common Reuse Scenarios**:

#### Key Reuse in Stream Ciphers / XOR
```python
# Same key encrypts multiple messages
c1 = m1 ⊕ key
c2 = m2 ⊕ key

# Attack: XOR ciphertexts
c1 ⊕ c2 = m1 ⊕ m2  # Key cancels out

# If m1 is known: m2 = m1 ⊕ c1 ⊕ c2
```

#### IV Reuse in CBC Mode
```python
# Same IV with different messages
c1 = encrypt_cbc(m1, key, IV)
c2 = encrypt_cbc(m2, key, IV)  # Same IV - LEAK!

# Attack: First blocks reveal relationship between m1 and m2
```

#### Nonce Reuse in CTR Mode
```python
# CTR mode with repeated nonce
# Behaves like stream cipher with same keystream
# Attack: Same as key reuse - XOR ciphertexts
```

#### RSA Key Reuse (Common Modulus)
```python
# Same message to multiple recipients with same n
c1 = m^e1 mod n
c2 = m^e2 mod n

# Attack: If gcd(e1, e2) = 1, can recover m without factoring n
```

**Action Item**: Check if any cryptographic material is used multiple times. This is almost always exploitable.

---

### Pattern 7: Encoding vs Encryption Confusion

**The Trick**: Data **looks** encrypted but is actually just encoded (no key required).

**Common Encoding Layers**:
1. Base64 encoding (looks like gibberish)
2. Hexadecimal representation
3. Binary representation (long string of 0s and 1s)
4. URL encoding (%20, %3A, etc.)
5. HTML entities (&#65; = 'A')
6. Custom base-N schemes

**Detection**:
- **Try common decodings first** before assuming encryption
- Use CyberChef Magic operation (auto-detects encodings)
- Look for characteristic patterns (Base64 ends with =, hex uses 0-9A-F)

**Multi-Layer Encoding**:
```
Original: "CTF{flag}"
→ Base64: "Q1RGe2ZsYWd9"
→ Hex: "513152475a6c5a735957643964413d3d"
→ Base64: "UTFSRzVsWnNaV2433941413d3d"
```

**Action Item**: Always try decoding before attempting cryptanalysis. Many "crypto" challenges are actually encoding challenges in disguise.

---

### Pattern 8: Hybrid Weaknesses (Weakest Link)

**The Trick**: Multiple crypto systems used together, but one weak component breaks the entire chain.

**Examples**:

#### Strong Encryption, Weak Key Derivation
```python
# AES-256 (strong) but password-based key (weak)
key = hashlib.md5(password.encode()).digest()  # Weak KDF
ciphertext = AES.new(key, AES.MODE_CBC, iv).encrypt(plaintext)

# Attack: Brute force password, not AES
```

#### Strong Signature, Weak Hash
```python
# RSA signature (strong) but MD5 hash (collision-prone)
signature = pow(md5(message), d, n)

# Attack: Find MD5 collision to forge signature
```

#### Secure Protocol, Insecure Implementation
```python
# TLS (strong) but certificate validation disabled
requests.get(url, verify=False)  # Vulnerable to MITM
```

**Action Item**: Analyze each component of a hybrid system. Attack the weakest link, not the strongest.

---

## CTF-Specific Shortcuts

### Shortcut 1: "Is it in factordb?"

For ANY RSA challenge, your first action should be:
```
1. Visit http://factordb.com/
2. Search for modulus n
3. If status = "FF" (Fully Factored):
   → Use factors to compute d
   → Decrypt immediately
   → Flag acquired in 2 minutes
```

**Why**: Many CTF challenges use "interesting" numbers (Mersenne numbers, factorial-related, etc.) that are already factored. This is often the intended solution.

---

### Shortcut 2: "Try dCode Auto-Solver"

For unknown classical ciphers:
```
1. Visit https://www.dcode.fr/cipher-identifier
2. Paste ciphertext
3. Try top 3 suggested ciphers
4. Use cipher-specific auto-solvers
```

**Why**: dCode has solved thousands of challenges. Its auto-detection is highly accurate for classical ciphers.

---

### Shortcut 3: "CyberChef Magic"

For unknown encodings or transformations:
```
1. Open https://gchq.github.io/CyberChef/
2. Use "Magic" operation
3. Let it auto-detect and decode
```

**Why**: Handles multi-layer encoding automatically. Saves manual trial-and-error.

---

### Shortcut 4: "RsaCtfTool First"

For any RSA challenge:
```bash
python3 RsaCtfTool.py --publickey key.pem --uncipherfile enc.txt
```

**Why**: Tries 30+ attacks automatically. If challenge uses standard RSA vulnerability, tool finds it in seconds.

---

## Challenge Author Mind Games

### Trick: Intentional Misdirection

**Pattern**: Challenge title or description suggests one approach, but solution is different.

**Examples**:
- Challenge named "AES-256" but actually uses XOR
- Description mentions "unbreakable encryption" but it's Base64
- File named "encrypted.rsa" but contains classical cipher

**Counter**: Trust your analysis over the challenge name. Verify what you're actually dealing with.

---

### Trick: Red Herrings

**Pattern**: Provided files or data that are irrelevant to the solution.

**Examples**:
- Multiple encrypted files, only one contains flag
- Extra parameters that aren't used in the challenge
- Decoy code that looks important but isn't

**Counter**: Focus on what's necessary. Don't get distracted by every piece of data.

---

### Trick: Layered Challenges

**Pattern**: Solving one cipher reveals another cipher (nested encryption).

**Example Flow**:
```
1. Base64 decode → Hex string
2. Hex decode → XOR encrypted data
3. XOR decrypt → Vigenère ciphertext
4. Vigenère decrypt → Flag
```

**Counter**: After each successful step, treat the output as a new challenge. Repeat reconnaissance process.

---

### Trick: Intentional Hints

**Pattern**: Challenge author provides subtle hints through:
- Variable names in source code
- Comments (even "commented out" code)
- Challenge description wording
- File names and metadata

**Examples**:
```python
# Source code hints
def encrypt(plaintext, e=3, n=modulus):  # e=3 is a hint!
    return pow(plaintext, e, n)

# File name hints
wieners-favorite.txt  # Suggests Wiener's attack
close_primes.py       # Suggests Fermat's factorization
```

**Counter**: Read everything carefully. Challenge authors often guide you toward the intended solution.

---

## Time-Saving Principles

### Principle 1: Automate First, Manual Second

**Order of Operations**:
1. Try automated tools (RsaCtfTool, dCode, CyberChef Magic)
2. If tools fail, analyze manually
3. Write custom script only when necessary

**Rationale**: Automated tools solve 70%+ of challenges. Use them.

---

### Principle 2: Start Simple

**Order of Complexity**:
1. Is it just encoded? (Try decoding)
2. Is it a known-weak implementation? (Try standard attacks)
3. Is there an obvious weakness? (Exploit it)
4. Does it require advanced techniques? (Research and implement)

**Rationale**: Most CTF challenges are solvable in minutes to hours, not days. If stuck, you're probably overthinking.

---

### Principle 3: Document Everything

**What to Track**:
- What you've tried (avoid repeating failed attempts)
- Intermediate results (may be useful later)
- Observations about the challenge (patterns, anomalies)
- URLs and resources consulted

**Rationale**: Crypto challenges often require iteration. Documentation prevents wasted time.

---

### Principle 4: Know When to Pivot

**Signs You Should Try Something Else**:
- Stuck for >15-20 minutes without progress
- Attack requires unreasonable computation time
- Solution feels overly complicated

**Action**: Re-examine your understanding of the challenge. Often you've missed something simple.

---

## Pattern Recognition Practice

**Build pattern recognition by**:
1. **Solving many challenges**: Patterns become obvious with exposure
2. **Reading writeups**: See how others recognize patterns
3. **Creating your own challenges**: Understanding author perspective helps
4. **Keeping a pattern journal**: Document patterns as you discover them

**Remember**: The more challenges you solve, the faster you'll recognize these patterns. They're your shortcut to quick solutions.

---

## Final Wisdom

> "In CTF crypto, the algorithm is rarely the weakness. The weakness is in how humans implement, configure, or use the algorithm."

Focus on implementation flaws, parameter choices, and usage patterns. Master these common tricks and you'll solve crypto challenges dramatically faster.
