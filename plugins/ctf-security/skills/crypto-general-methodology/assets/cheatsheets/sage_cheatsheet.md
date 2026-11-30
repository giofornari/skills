# SageMath Cheatsheet for CTF Cryptography

Quick reference for SageMath operations commonly used in crypto CTFs.

## Installation

```bash
# Ubuntu/Debian
sudo apt install sagemath

# macOS (Homebrew)
brew install sage

# Docker
docker run -it sagemath/sagemath:latest

# Online (SageCell)
# Visit: https://sagecell.sagemath.org/
```

## Running SageMath

```bash
# Interactive shell
sage

# Execute .sage file
sage script.sage

# Convert .sage to .py
sage --preparse script.sage  # Creates script.sage.py
python3 script.sage.py
```

---

## Number Theory

### Factorization
```python
# Factor an integer
factor(123456789)
# Output: 3^2 * 3607 * 3803

# Get factors as list
list(factor(123456789))
# Output: [(3, 2), (3607, 1), (3803, 1)]

# Check if prime
is_prime(65537)  # True
```

### Modular Arithmetic
```python
# Modular inverse
inverse_mod(3, 7)  # 5, because 3*5 ≡ 1 (mod 7)

# Modular exponentiation
power_mod(2, 10, 100)  # 2^10 mod 100 = 24

# GCD
gcd(48, 18)  # 6

# Extended GCD (returns gcd, x, y where gcd = ax + by)
xgcd(12, 18)  # (6, -1, 1) because 6 = 12*(-1) + 18*1
```

### Chinese Remainder Theorem
```python
# Solve system of congruences
# x ≡ 2 (mod 3)
# x ≡ 3 (mod 5)
# x ≡ 2 (mod 7)
CRT_list([2, 3, 2], [3, 5, 7])  # 23
```

### Euler's Totient Function
```python
euler_phi(10)  # 4 (numbers coprime to 10: 1,3,7,9)
```

---

## RSA-Specific Operations

### Key Generation
```python
# Generate RSA primes
p = random_prime(2^512)
q = random_prime(2^512)
n = p * q
phi = (p-1) * (q-1)
e = 65537
d = inverse_mod(e, phi)
```

### Encryption/Decryption
```python
# Encrypt
m = 123456
c = power_mod(m, e, n)

# Decrypt
m_recovered = power_mod(c, d, n)
```

### Wiener's Attack (Small d)
```python
def wiener_attack(e, n):
    # Continued fraction expansion of e/n
    cf = continued_fraction(e/n)
    convergents_list = cf.convergents()

    for c in convergents_list:
        k = c.numerator()
        d = c.denominator()

        if k == 0:
            continue

        phi_possible = (e*d - 1) // k

        # Solve for p, q from n and phi
        b = n - phi_possible + 1
        discriminant = b^2 - 4*n

        if discriminant >= 0:
            sqrt_disc = sqrt(discriminant)
            if sqrt_disc in ZZ:  # Perfect square
                p = (b + sqrt_disc) // 2
                q = (b - sqrt_disc) // 2
                if p * q == n:
                    return d

    return None

# Usage
d = wiener_attack(e, n)
```

### Fermat's Factorization (Close Primes)
```python
def fermat_factor(n):
    a = ceil(sqrt(n))
    b2 = a^2 - n

    while not is_square(b2):
        a += 1
        b2 = a^2 - n

    b = sqrt(b2)
    p = a + b
    q = a - b
    return (int(p), int(q))

# Usage
p, q = fermat_factor(n)
```

---

## Discrete Logarithm

### Basic DLP
```python
# Solve g^x ≡ h (mod p)
g = 2
h = 15
p = 17

x = discrete_log(h, Mod(g, p))
# or
x = discrete_log_generic(h, Mod(g, p))
```

### Baby-Step Giant-Step
```python
# Manually implement for educational purposes
def baby_giant(g, h, p):
    m = ceil(sqrt(p))

    # Baby steps: compute g^j for j=0..m
    baby = {power_mod(g, j, p): j for j in range(m)}

    # Giant steps: compute h * (g^(-m))^i for i=0..m
    g_inv_m = power_mod(g, -m, p)
    gamma = h
    for i in range(m):
        if gamma in baby:
            return i*m + baby[gamma]
        gamma = (gamma * g_inv_m) % p

    return None
```

### Pohlig-Hellman (For Smooth Order)
```python
# If order p-1 has small prime factors, use pohlig_hellman
# Built-in: discrete_log() automatically uses it when applicable
p = 1009
g = Mod(11, p)
h = Mod(123, p)
x = discrete_log(h, g)  # Uses Pohlig-Hellman if p-1 is smooth
```

---

## Elliptic Curves

### Define Curve
```python
# Curve: y^2 = x^3 + ax + b (mod p)
p = 2^256 - 2^32 - 977  # secp256k1 prime
a = 0
b = 7
E = EllipticCurve(GF(p), [a, b])

# Define point
G = E([0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
        0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8])

# Scalar multiplication
Q = 12345 * G
```

### Elliptic Curve DLP
```python
# Solve k*G = Q for k
k = discrete_log(Q, G, operation='+')
```

---

## Lattices

### LLL Algorithm (Lattice Reduction)
```python
# Define lattice basis as matrix
M = Matrix(ZZ, [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 10]
])

# Apply LLL reduction
M_reduced = M.LLL()
print(M_reduced)
```

### Coppersmith's Method (Finding Small Roots)
```python
# Find small roots of polynomial mod n
# Example: f(x) = x^3 + 2x^2 + 3x + 4 (mod n), find x < X
n = 12345678901234567890
P.<x> = PolynomialRing(Zmod(n))
f = x^3 + 2*x^2 + 3*x + 4

# Find roots with |x| < X
X = 1000
roots = f.small_roots(X=X, beta=0.5)
print(roots)
```

---

## Polynomials

### Define Polynomial Ring
```python
# Over integers
R.<x> = PolynomialRing(ZZ)
f = x^2 + 2*x + 1

# Over finite field
R.<x> = PolynomialRing(GF(7))
g = x^2 + 3*x + 2
```

### Polynomial Operations
```python
# Roots
f.roots()

# Factorization
f.factor()

# GCD of polynomials
gcd(f, g)

# Evaluate
f(5)  # Evaluate f at x=5
```

---

## Matrices

### Create Matrix
```python
# From list
M = Matrix(ZZ, [[1, 2], [3, 4]])

# Identity matrix
I = identity_matrix(ZZ, 3)

# Zero matrix
Z = zero_matrix(ZZ, 2, 3)
```

### Matrix Operations
```python
# Determinant
M.det()

# Inverse (over rationals)
M_inv = M^(-1)

# Eigenvalues
M.eigenvalues()

# Row echelon form
M.echelon_form()
```

---

## Continued Fractions

```python
# Convergents (used in Wiener's attack)
cf = continued_fraction(355/113)
cf.convergents()
# [3, 22/7, 333/106, 355/113]

# Infinite expansion
cf2 = continued_fraction(e)  # Euler's number
```

---

## Useful Conversions

### Integer ↔ Bytes
```python
# Integer to bytes
n = 123456789
bytes_data = n.to_bytes((n.bit_length() + 7) // 8, 'big')

# Bytes to integer
n_recovered = int.from_bytes(bytes_data, 'big')
```

### Integer ↔ String
```python
# String to integer (ASCII)
s = "Hello"
n = int.from_bytes(s.encode(), 'big')

# Integer to string
s_recovered = n.to_bytes((n.bit_length() + 7) // 8, 'big').decode()
```

---

## Performance Tips

### Use Appropriate Number Types
```python
# Integer type matters
n = ZZ(123456789)  # SageMath integer (faster for many operations)
n_py = int(123456789)  # Python int

# For large numbers, Sage integers are faster
```

### Precompute When Possible
```python
# Precompute inverse for repeated use
e_inv = inverse_mod(e, phi)

# Use it multiple times without recomputing
for c in ciphertexts:
    m = power_mod(c, e_inv, n)
```

---

## Debugging

### Check Types
```python
type(n)  # See object type
parent(n)  # See mathematical structure (e.g., Integer Ring)
```

### Verbose Output
```python
# Show detailed computation
set_verbose(2)

# Reset verbosity
set_verbose(0)
```

---

## Common CTF Patterns

### Pattern 1: RSA with Known Factors
```python
# Given p, q, e, c
phi = (p-1) * (q-1)
d = inverse_mod(e, phi)
m = power_mod(c, d, n)
print(hex(m)[2:].decode('hex'))  # Flag as string
```

### Pattern 2: Broadcast Attack (Hastad)
```python
# Same message m, different n_i, same e=3
# Given c1, c2, c3 and n1, n2, n3
from sage.all import CRT_list

# Use CRT to find m^3
m_cubed = CRT_list([c1, c2, c3], [n1, n2, n3])

# Take cube root
m = int(m_cubed^(1/3))
```

### Pattern 3: Polynomial GCD
```python
# Find GCD of polynomials to recover secrets
P.<x> = PolynomialRing(Zmod(n))
f1 = x^2 + a1*x + b1
f2 = x^2 + a2*x + b2
g = gcd(f1, f2)  # May reveal factors of n
```

---

## Online Resources

- **Official Docs**: https://doc.sagemath.org/
- **Reference Manual**: https://doc.sagemath.org/html/en/reference/
- **SageCell (online)**: https://sagecell.sagemath.org/

---

Remember: SageMath is Python-based but has its own syntax for mathematical objects. When in doubt, check types with `type()` and use appropriate conversions.
