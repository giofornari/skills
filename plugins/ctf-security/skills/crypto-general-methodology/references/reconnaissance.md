# Cryptography Challenge Reconnaissance

How to identify unknown ciphers, encodings, and cryptographic schemes in CTF challenges.

## Overview

The first critical step in solving any crypto challenge is **correctly identifying what you're dealing with**. This guide provides systematic approaches to recognize cipher types, encoding schemes, and cryptographic primitives from ciphertext analysis alone.

---

## Initial Analysis Checklist

Before diving into specific techniques, gather these basic observations:

### 1. File Characteristics
```bash
file <filename>                    # Identify file type
ls -lh <filename>                  # Check file size
xxd <filename> | head             # View hex dump (first bytes)
strings <filename>                # Extract printable strings
```

**What to note**:
- File size and structure
- Presence of headers or magic bytes
- Encoding format (ASCII, binary, hex)
- Any embedded metadata or comments

### 2. Visual Inspection

**Character set analysis**:
- Only letters (A-Z)? → Likely classical cipher
- Alphanumeric? → Could be Base64, hex, or modern cipher output
- Binary data? → Modern cryptography or encoding
- Special characters? → Check specific encoding schemes

**Length patterns**:
- Multiple of 16 bytes? → Possibly AES (block cipher)
- Multiple of 8 bytes? → Possibly DES or other 64-bit block cipher
- Same length as plaintext? → Stream cipher or classical cipher
- Longer than expected? → May include padding or encoding overhead

**Repeating patterns**:
- Identical blocks visible? → ECB mode block cipher
- Regular structure? → Fixed-size encoding or padding
- No patterns? → Good cryptography or strong encoding

---

## Automated Identification Tools

### CyberChef Magic Operation

**Best for**: Unknown data, multi-layer encoding

**Usage**:
1. Open https://gchq.github.io/CyberChef/
2. Load your ciphertext
3. Use "Magic" operation (search for it)
4. Magic automatically tries multiple decoding/decryption methods
5. Review suggestions ranked by likelihood

**Strengths**:
- Detects common encodings automatically
- Handles multi-layer encoding (Base64 → Hex → etc.)
- Fast experimentation with different approaches

**Example output**:
```
Magic found: From Base64 → From Hex
Result: "CTF{this_was_double_encoded}"
```

### dCode Cipher Identifier

**Best for**: Classical ciphers, historical encryption

**URL**: https://www.dcode.fr/cipher-identifier

**Usage**:
1. Paste ciphertext into identifier
2. dCode analyzes character frequencies and patterns
3. Provides ranked list of likely cipher types
4. Click suggested cipher to access specialized solver

**Strengths**:
- Excellent for classical ciphers (Caesar, Vigenère, substitution)
- Considers language-specific patterns
- Direct links to solving tools

**Limitations**:
- Less effective for modern cryptography
- Requires sufficient ciphertext for statistical analysis

---

## Manual Identification Techniques

### Character Frequency Analysis

One of the most powerful techniques for identifying substitution-based ciphers.

**Method**:
```python
from collections import Counter

def frequency_analysis(text):
    # Remove non-alphabetic characters
    text = ''.join(c for c in text.upper() if c.isalpha())

    # Count character frequencies
    freq = Counter(text)
    total = sum(freq.values())

    # Calculate percentages
    for char, count in freq.most_common():
        print(f"{char}: {count:4d} ({100*count/total:5.2f}%)")

# Expected English frequencies (top letters)
# E: 12.7%, T: 9.1%, A: 8.2%, O: 7.5%, I: 7.0%, N: 6.7%
```

**Interpretation**:
- **Matches English frequencies**: Monoalphabetic substitution cipher
- **Flat distribution**: Polyalphabetic cipher (Vigenère) or modern encryption
- **Specific pattern**: Might indicate cipher type or language

**Example**:
```
Ciphertext: "WKLV LV D WHVW"
Analysis shows 'L' and 'V' are most common
Caesar shift detected (shift = 3)
Plaintext: "THIS IS A TEST"
```

### Index of Coincidence (IC)

Statistical measure to distinguish cipher types, especially useful for Vigenère.

**Formula**: IC = Σ(ni * (ni-1)) / (N * (N-1))
- ni = frequency of character i
- N = total characters

**Interpretation**:
- **IC ≈ 0.065-0.070**: English plaintext or monoalphabetic substitution
- **IC ≈ 0.038-0.045**: Polyalphabetic cipher (Vigenère, multiple substitution alphabets)
- **IC ≈ 0.038**: Random data or strong modern encryption

**Python implementation**:
```python
def index_of_coincidence(text):
    text = ''.join(c for c in text.upper() if c.isalpha())
    N = len(text)
    freq = Counter(text)

    ic = sum(n * (n-1) for n in freq.values()) / (N * (N-1))
    return ic

# Usage
ic = index_of_coincidence(ciphertext)
if ic > 0.06:
    print("Likely monoalphabetic substitution")
elif ic > 0.04:
    print("Likely polyalphabetic (Vigenère)")
else:
    print("Modern encryption or random data")
```

### Pattern Recognition

#### Repeating Sequences (Kasiski Examination)

**Purpose**: Detect Vigenère cipher and estimate key length

**Method**:
1. Find repeating sequences (3+ characters) in ciphertext
2. Measure distances between repetitions
3. Compute GCD of distances
4. GCD likely reveals key length multiples

**Example**:
```
Ciphertext: "ABCDEFABCXYZABC..."
"ABC" appears at positions 0, 6, 15
Distances: 6, 9
GCD(6, 9) = 3
Likely key length: 3 (or multiple of 3)
```

**Python implementation**:
```python
from math import gcd
from functools import reduce

def find_repeats(text, min_length=3):
    positions = {}
    for i in range(len(text) - min_length):
        substring = text[i:i+min_length]
        if substring in positions:
            positions[substring].append(i)
        else:
            positions[substring] = [i]

    # Keep only repeating sequences
    repeats = {k: v for k, v in positions.items() if len(v) > 1}

    # Calculate distances
    distances = []
    for pattern, pos_list in repeats.items():
        for i in range(len(pos_list)-1):
            distances.append(pos_list[i+1] - pos_list[i])

    # Find GCD of all distances
    if distances:
        key_length = reduce(gcd, distances)
        return key_length
    return None
```

---

## Encoding vs. Encryption

A critical distinction: **encoding** is reversible without a key, **encryption** requires a key.

### Common Encoding Schemes

#### Base64
**Characteristics**:
- Characters: A-Z, a-z, 0-9, +, /
- Padding with = or == at end
- Length increase: ~33% over original
- Example: `SGVsbG8gV29ybGQh` → "Hello World!"

**Quick check**:
```python
import base64
try:
    decoded = base64.b64decode(text)
    if decoded.isprintable():
        print("Likely Base64:", decoded)
except:
    pass
```

#### Hexadecimal
**Characteristics**:
- Characters: 0-9, A-F (or a-f)
- Even number of characters
- Length exactly 2× original
- Example: `48656c6c6f` → "Hello"

**Quick check**:
```python
try:
    decoded = bytes.fromhex(text)
    if decoded.isprintable():
        print("Likely hex:", decoded)
except:
    pass
```

#### Binary
**Characteristics**:
- Only 0 and 1
- Length exactly 8× original (usually)
- Example: `01001000 01101001` → "Hi"

#### URL Encoding
**Characteristics**:
- Contains %XX sequences (hex-encoded bytes)
- Example: `Hello%20World%21` → "Hello World!"

#### Base32
**Characteristics**:
- Characters: A-Z, 2-7
- Padding with =
- Example: `JBSWY3DPEBLW64TMMQ======` → "Hello World"

### Detection Strategy

```python
def detect_encoding(text):
    # Base64
    if set(text).issubset(set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=')):
        return "Possibly Base64"

    # Hex
    if all(c in '0123456789ABCDEFabcdef' for c in text):
        return "Possibly Hexadecimal"

    # Binary
    if all(c in '01 ' for c in text):
        return "Possibly Binary"

    # Base32
    if set(text).issubset(set('ABCDEFGHIJKLMNOPQRSTUVWXYZ234567=')):
        return "Possibly Base32"

    return "Unknown or encrypted"
```

---

## RSA Identification

### Indicators
- Large numbers (hundreds to thousands of digits)
- Challenge provides (n, e, c) or public key file
- Keywords: "public key", "RSA", "modulus"

### Quick Analysis
```python
import math

n = <modulus>
e = <public_exponent>
c = <ciphertext>

# Check sizes
print(f"n bits: {n.bit_length()}")  # Typically 1024, 2048, 4096
print(f"e value: {e}")               # Common: 3, 65537

# Small e with small message?
if e <= 5:
    # Try direct eth root
    m = gmpy2.iroot(c, e)
    if m[1]:  # Exact root exists
        print("Direct root attack possible!")

# Check factordb
# Manually visit: http://factordb.com/index.php?query=<n>
```

---

## AES/Block Cipher Identification

### Indicators
- Ciphertext length is multiple of 16 (AES block size)
- Binary data, appears random
- Challenge mentions "AES", "block cipher", or mode (ECB, CBC)

### Quick Analysis
```python
# Check for ECB mode (repeated blocks)
def detect_ecb(ciphertext, block_size=16):
    blocks = [ciphertext[i:i+block_size] for i in range(0, len(ciphertext), block_size)]
    if len(blocks) != len(set(blocks)):
        return "ECB mode likely (repeated blocks)"
    return "Not ECB mode"

# Check length
if len(ciphertext) % 16 == 0:
    print("Possible AES (128-bit blocks)")
```

---

## Classical Cipher Quick Reference

| Cipher Type | Key Indicator | IC Value | Pattern |
|-------------|---------------|----------|---------|
| **Caesar/ROT** | Shifted alphabet | ~0.065 | All letters shifted uniformly |
| **Vigenère** | Repeating key | ~0.04-0.05 | Repeating sequences visible |
| **Substitution** | Letter mapping | ~0.065 | Frequency matches English |
| **Transposition** | Rearranged letters | ~0.065 | Letters present, reordered |
| **Playfair** | Digraph-based | ~0.051 | Paired letters, J→I |

---

## Decision Tree for Unknown Ciphertext

```
START: Unknown ciphertext

├─ Contains only 0-9, A-F (or a-f)?
│  └─> Try hex decode → If readable, DONE. Else, continue.
│
├─ Contains A-Z, a-z, 0-9, +, /, ends with =?
│  └─> Try Base64 decode → If readable, DONE. Else, continue.
│
├─ Only letters (A-Z), no numbers?
│  ├─> Calculate Index of Coincidence
│  │   ├─> IC ≈ 0.065? → Try substitution cipher (frequency analysis)
│  │   └─> IC ≈ 0.04? → Try Vigenère (Kasiski examination)
│  └─> Try dCode cipher identifier
│
├─ Binary data, length multiple of 16?
│  └─> Likely AES/block cipher → Check for ECB patterns
│
├─ Large numbers provided (n, e, c)?
│  └─> RSA challenge → Check factordb, try RsaCtfTool
│
├─ Source code provided?
│  └─> Analyze implementation for custom crypto or weaknesses
│
└─ Still unknown?
   └─> Use CyberChef Magic operation for automated detection
```

---

## Pro Tips for Reconnaissance

### 1. Start Broad, Then Narrow
- Use automated tools (Magic, dCode identifier) first
- Then apply specific techniques based on results
- Don't assume - test your hypothesis

### 2. Consider Context
- Challenge title and description often contain hints
- Point value indicates difficulty (low points = simpler cipher)
- Provided files suggest attack surface

### 3. Multiple Layers
- If one decode reveals more gibberish, keep going
- Common pattern: Base64 → Hex → XOR → Plaintext
- Document each layer's transformation

### 4. Trust Your Tools
- CyberChef and dCode are highly accurate
- If they suggest something, try it
- But verify results make sense

### 5. Know When to Move On
- If stuck on identification for >10 minutes, try a different approach
- Sometimes implementing an attack reveals the cipher type
- Ask for hints or review challenge description again

---

## Practice Makes Perfect

**Build identification skills by**:
- Solving practice challenges (Cryptopals, OverTheWire)
- Creating your own ciphertexts and identifying them
- Studying writeups to see how others identify ciphers
- Building a reference collection of cipher characteristics

**Remember**: Quick and accurate identification is often half the battle in crypto CTFs. Master these reconnaissance techniques and you'll solve challenges much faster.
