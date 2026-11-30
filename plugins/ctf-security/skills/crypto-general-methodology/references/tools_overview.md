# CTF Cryptography Tools Overview

Comprehensive guide to tools used for solving crypto CTF challenges, organized by category and use case.

## Quick Decision Tree

```
┌─ Need to identify unknown cipher/encoding?
│  └─> Use: CyberChef Magic, dCode Cipher Identifier
│
├─ RSA challenge with known n?
│  └─> Use: factordb.com (check if already factored)
│
├─ RSA challenge with complex parameters?
│  └─> Use: RsaCtfTool (automated attacks), SageMath (custom attacks)
│
├─ Classical cipher (Caesar, Vigenère, substitution)?
│  └─> Use: dCode specific solvers
│
├─ Block cipher challenge (AES)?
│  └─> Use: Python PyCrypto/PyCryptodome
│
├─ Complex mathematical problem?
│  └─> Use: SageMath (number theory), z3 (constraint solving)
│
├─ PRNG or randomness challenge?
│  └─> Use: Python random analysis, randcrack, custom scripts
│
└─ Password-based encryption?
   └─> Use: John the Ripper, Hashcat
```

---

## Online Tools (No Installation Required)

### CyberChef
**URL**: https://gchq.github.io/CyberChef/

**Primary Uses**:
- Quick encoding/decoding (Base64, hex, binary, URL encoding)
- Multi-layer decoding chains
- Data format conversion
- XOR operations with known/unknown keys
- Hash operations
- **Magic operation**: Automatic detection of encoding

**When to Use**:
- First tool to try for unknown data
- Building decoding pipelines
- Quick experiments with transformations
- Visual data analysis

**Example Operations**:
```
From Hex → To Base64 → XOR with key → From Base64
```

**Pro Tips**:
- Use "Magic" operation for auto-detection
- Save useful recipes for reuse
- Fork operation to try multiple approaches simultaneously
- Download as standalone HTML for offline use

---

### dCode (dcode.fr)
**URL**: https://www.dcode.fr/

**Primary Uses**:
- Classical cipher identification
- Automated classical cipher solving:
  - Caesar cipher / ROT-N
  - Vigenère cipher
  - Substitution ciphers
  - Transposition ciphers
  - Affine cipher
  - Rail fence cipher
- Cipher identifier (auto-detect)
- Encoding schemes
- Mathematical tools

**When to Use**:
- Challenge involves classical/historical ciphers
- Unknown cipher needs identification
- Quick brute force of simple ciphers

**Best Features**:
- **Cipher Identifier**: Upload ciphertext, get likely cipher types
- **Automatic solvers**: Many ciphers have auto-solve buttons
- **Index of Coincidence calculator**: For Vigenère key length
- **Frequency analysis**: Automatic letter frequency analysis

**Workflow**:
1. Use "Cipher Identifier" on unknown ciphertext
2. Try top 3 suggested cipher types
3. Use cipher-specific solver with automatic mode
4. Verify result makes sense (readable plaintext)

---

### Factordb
**URL**: http://factordb.com/

**Primary Uses**:
- Check if RSA modulus n is already factored
- Database of known integer factorizations
- Discover prime factors of large numbers

**When to Use**:
- **ALWAYS check first** for any RSA challenge
- When you have large composite number to factor
- Before spending time on factorization attempts

**Usage**:
```
1. Copy RSA modulus n
2. Paste into factordb search
3. If status = "FF" (Fully Factored), factors are shown
4. Use p and q to compute d and decrypt
```

**Pro Tip**: Many CTF challenges use "interesting" numbers that are already in factordb. This is often the intended solution path.

---

### Crypto Stack Exchange
**URL**: https://crypto.stackexchange.com/

**Primary Uses**:
- Research specific attacks
- Understand cryptographic concepts
- Find implementation examples
- Ask questions about crypto theory

**When to Use**:
- Need to understand a specific attack (Wiener's, Coppersmith's)
- Clarify mathematical concepts
- Find research papers or references

---

## Programming Languages & Libraries

### Python with PyCryptodome

**Installation**:
```bash
pip install pycryptodome
```

**Primary Uses**:
- Implementing custom crypto attacks
- AES encryption/decryption
- RSA operations
- Hashing and MACs
- General crypto operations

**Common Imports**:
```python
# RSA and number theory
from Crypto.Util.number import getPrime, inverse, GCD, bytes_to_long, long_to_bytes

# AES operations
from Crypto.Cipher import AES

# Public key operations
from Crypto.PublicKey import RSA

# Hashing
from Crypto.Hash import SHA256, MD5
```

**When to Use**:
- Custom implementation needed
- No automated tool available
- Need precise control over crypto operations
- Scripting attacks against challenge servers

**Example: Basic RSA Decryption**
```python
from Crypto.Util.number import inverse, long_to_bytes

# Given n, e, c and factors p, q
phi = (p - 1) * (q - 1)
d = inverse(e, phi)
m = pow(c, d, n)
flag = long_to_bytes(m)
print(flag.decode())
```

---

### SageMath

**Installation**:
```bash
# Ubuntu/Debian
sudo apt install sagemath

# macOS (via Homebrew)
brew install sage

# Or use Docker
docker run -it sagemath/sagemath:latest
```

**Primary Uses**:
- Advanced RSA attacks (Wiener's attack, Coppersmith's method)
- Lattice-based cryptanalysis
- Discrete logarithm problems
- Elliptic curve cryptography
- Polynomial manipulation
- Number theory computations

**When to Use**:
- Attack requires advanced algebra or number theory
- Need symbolic computation
- Lattice reduction (LLL algorithm)
- Working with finite fields or elliptic curves
- Python libraries are insufficient

**Key Functions**:
```python
# Number theory
factor(n)                    # Factor integer
is_prime(n)                  # Primality test
discrete_log(h, g, ord)      # Solve discrete log

# Lattice operations
matrix(...)                  # Create matrices
M.LLL()                      # Lattice reduction

# Polynomials
R.<x> = PolynomialRing(Zmod(n))  # Polynomial ring
f.small_roots()              # Coppersmith's method
```

**Example: Wiener's Attack**
```python
def wiener_attack(e, n):
    # Continued fraction expansion
    cf = continued_fraction(e/n)
    convergents = cf.convergents()

    for c in convergents:
        k = c.numerator()
        d = c.denominator()
        if k != 0 and (e*d - 1) % k == 0:
            phi = (e*d - 1) // k
            # Check if phi is correct
            # ... (validation code)
            return d
    return None
```

---

### z3 Theorem Prover

**Installation**:
```bash
pip install z3-solver
```

**Primary Uses**:
- Constraint solving
- Reverse engineering custom crypto schemes
- Solving systems of equations
- Boolean satisfiability (SAT) problems

**When to Use**:
- Custom encryption algorithm with known plaintext/ciphertext
- Need to find values satisfying complex constraints
- Symbolic execution of crypto code
- Reverse engineering obscure transformations

**Example: Solving Custom Cipher**
```python
from z3 import *

# Create symbolic variables
key = [BitVec(f'k{i}', 8) for i in range(16)]

# Add constraints from known plaintext/ciphertext pairs
s = Solver()
s.add(encrypt(plaintext1, key) == ciphertext1)
s.add(encrypt(plaintext2, key) == ciphertext2)

if s.check() == sat:
    m = s.model()
    recovered_key = [m[k].as_long() for k in key]
```

---

## Specialized Crypto Tools

### RsaCtfTool

**Repository**: https://github.com/RsaCtfTool/RsaCtfTool

**Installation**:
```bash
git clone https://github.com/RsaCtfTool/RsaCtfTool.git
cd RsaCtfTool
pip install -r requirements.txt
```

**Primary Uses**:
- Automated RSA attack attempts
- Tries multiple factorization methods
- Small exponent attacks
- Common modulus attacks
- Wiener's attack
- Fermat's attack

**When to Use**:
- Any RSA challenge where you have public key
- Before writing custom RSA attack code
- As first attempt on RSA challenges

**Usage**:
```bash
# Attack with public key
python3 RsaCtfTool.py --publickey public.pem --uncipherfile encrypted.txt

# Attack with parameters
python3 RsaCtfTool.py -n <modulus> -e <exponent> --uncipher <ciphertext>

# Specify attack methods
python3 RsaCtfTool.py --publickey key.pem --attack wiener,fermat,factordb

# Multiple keys (common modulus attack)
python3 RsaCtfTool.py --publickey key1.pem --publickey key2.pem --uncipherfile enc.txt
```

**Supported Attacks**:
- factordb: Check online database
- wiener: Wiener's attack (small d)
- fermat: Fermat's factorization (close p, q)
- pollard_p_1: Pollard's p-1 method
- williams_p_1: Williams' p+1 method
- ecm: Elliptic curve method
- And 30+ more...

---

### John the Ripper

**Installation**:
```bash
# Most Linux distros
sudo apt install john

# macOS
brew install john
```

**Primary Uses**:
- Password cracking
- Hash cracking
- Brute force attacks on encrypted files
- Dictionary attacks

**When to Use**:
- Challenge involves password-based encryption
- Need to crack hashes (MD5, SHA, etc.)
- Weak passwords suspected
- Have wordlists to try

**Usage**:
```bash
# Crack password hash
john --wordlist=rockyou.txt hashes.txt

# Show cracked passwords
john --show hashes.txt

# Brute force with rules
john --rules --wordlist=wordlist.txt hashes.txt
```

---

### Hashcat

**Installation**:
```bash
# Ubuntu/Debian
sudo apt install hashcat

# macOS
brew install hashcat
```

**Primary Uses**:
- GPU-accelerated password cracking
- Faster than John for large keyspaces
- Wide hash type support
- Custom attack modes

**When to Use**:
- Large password/key space to search
- Have GPU available
- John the Ripper is too slow
- Need custom attack patterns

**Usage**:
```bash
# Dictionary attack
hashcat -m <hash_type> -a 0 hashes.txt wordlist.txt

# Brute force (example: 8-char alphanumeric)
hashcat -m <hash_type> -a 3 hashes.txt ?a?a?a?a?a?a?a?a

# Common hash types:
# 0 = MD5
# 100 = SHA1
# 1400 = SHA256
```

---

## Mathematical Software

### SymPy (Python Library)

**Installation**:
```bash
pip install sympy
```

**Primary Uses**:
- Symbolic mathematics in Python
- Solving equations
- Number theory functions
- Lightweight alternative to SageMath

**Common Operations**:
```python
from sympy import *
from sympy.ntheory import *

# Modular arithmetic
mod_inverse(e, phi)           # Modular inverse

# Equation solving
solve(equation, variable)     # Solve equations

# Number theory
isprime(n)                    # Primality test
factorint(n)                  # Integer factorization
```

---

### gmpy2 (Fast Arbitrary Precision Math)

**Installation**:
```bash
pip install gmpy2
```

**Primary Uses**:
- Fast arithmetic with very large numbers
- Performance improvement over Python's builtin int
- Efficient modular exponentiation

**Usage**:
```python
import gmpy2

# Fast operations on large numbers
gmpy2.powmod(base, exp, mod)  # Fast modular exponentiation
gmpy2.invert(a, m)            # Modular inverse
gmpy2.gcd(a, b)               # Greatest common divisor
gmpy2.is_prime(n)             # Primality test
```

---

## PRNG-Specific Tools

### randcrack (Python)

**Installation**:
```bash
pip install randcrack
```

**Primary Uses**:
- Recover state of Python's random.Random (MT19937)
- Predict future outputs after observing 624 outputs

**Usage**:
```python
from randcrack import RandCrack

rc = RandCrack()

# Feed 624 observed 32-bit outputs
for i in range(624):
    rc.submit(observed_output[i])

# Now predict next outputs
predicted = rc.predict_getrandbits(32)
```

**When to Use**:
- Challenge uses Python's `random` module (not `secrets`)
- You can observe multiple random outputs
- Need to predict future random values

---

## Tool Selection Strategy

### For Quick Analysis:
1. **CyberChef** - Try Magic operation on unknown data
2. **dCode** - If looks like classical cipher
3. **factordb** - If RSA challenge

### For Implementation:
- **Simple scripts**: Python + PyCryptodome
- **Math-heavy**: SageMath
- **Constraint problems**: z3

### For Automated Attacks:
- **RSA**: RsaCtfTool first, then manual if it fails
- **Classical**: dCode auto-solvers
- **Passwords**: John or Hashcat

### For Research:
- **Understanding attacks**: Crypto Stack Exchange, research papers
- **Tool documentation**: GitHub repos, official docs

---

## Building Your Toolkit

### Essential Setup
```bash
# Core Python libraries
pip install pycryptodome sympy gmpy2 z3-solver randcrack

# SageMath (choose one method)
# - System package manager
# - Docker container
# - Build from source

# RsaCtfTool
git clone https://github.com/RsaCtfTool/RsaCtfTool.git

# Bookmark online tools
# - https://gchq.github.io/CyberChef/
# - https://www.dcode.fr/
# - http://factordb.com/
```

### Useful Utilities
```bash
# Hex/ASCII conversion
xxd, hexdump

# Binary analysis
file, strings, binwalk

# Network tools (for challenge servers)
nc (netcat), curl, python requests
```

---

## Remember

- **Start with automated tools** - They're fast and cover common cases
- **Learn tool capabilities** - Know what each tool can do
- **Keep tools updated** - New attacks and features are added regularly
- **Build a personal toolkit** - Save scripts and useful code snippets
- **Document your solutions** - Reference them in future challenges

The right tool makes challenges dramatically easier. Always check if an automated solution exists before implementing from scratch.
