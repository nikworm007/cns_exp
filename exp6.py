"""
Experiment 6: Implement and analyze RSA cryptosystem (single file)

Features:
- Small RSA key generation (probabilistic Miller–Rabin; default 512-bit)
- Encrypt/decrypt strings (UTF-8) with automatic chunking
- Minimal demo in __main__

Run:  python exp6.py
Note: For teaching simplicity, this code is compact and not hardened for production use.
"""
import os
import random
from math import gcd

# ---------- Primes ----------

def _miller_rabin(n, k=8):
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    if n in small_primes:
        return True
    for p in small_primes:
        if n % p == 0:
            return False
    # write n-1 = d * 2^s
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(k):
        a = random.randrange(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for __ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def _rand_odd(bits):
    return (1 << (bits - 1)) | (int.from_bytes(os.urandom(bits // 8), "big") | 1)


def _gen_prime(bits=256):
    while True:
        n = _rand_odd(bits)
        if _miller_rabin(n):
            return n


# ---------- RSA core ----------

def _egcd(a, b):
    if b == 0:
        return (1, 0, a)
    x1, y1, g = _egcd(b, a % b)
    return (y1, x1 - (a // b) * y1, g)


def _inv_mod(a, m):
    x, y, g = _egcd(a, m)
    if g != 1:
        raise ValueError("No modular inverse")
    return x % m


def rsa_keygen(bits=512, e=65537):
    while True:
        p = _gen_prime(bits // 2)
        q = _gen_prime(bits // 2)
        if p == q:
            continue
        n = p * q
        phi = (p - 1) * (q - 1)
        if gcd(e, phi) == 1:
            d = _inv_mod(e, phi)
            return (n, e), (n, d)


# ---------- Message helpers ----------

def _max_chunk_len(n):
    # for PKCS#1-less raw RSA, ensure m < n. We use 0x00 prefix to avoid leading zero loss.
    # choose chunk so that int_val < n
    n_bytes = (n.bit_length() + 7) // 8
    return max(1, n_bytes - 1)


def rsa_encrypt(plaintext: str, pubkey):
    n, e = pubkey
    data = plaintext.encode("utf-8")
    chunk = _max_chunk_len(n)
    out_blocks = []
    for i in range(0, len(data), chunk):
        block = data[i:i+chunk]
        m = int.from_bytes(b"\x00" + block, "big")
        c = pow(m, e, n)
        out_blocks.append(c.to_bytes((n.bit_length() + 7)//8, "big"))
    return b"".join(out_blocks)


def rsa_decrypt(cipher: bytes, privkey):
    n, d = privkey
    size = (n.bit_length() + 7)//8
    out = bytearray()
    for i in range(0, len(cipher), size):
        block = cipher[i:i+size]
        c = int.from_bytes(block, "big")
        m = pow(c, d, n)
        mb = m.to_bytes(size, "big")
        out.extend(mb.lstrip(b"\x00"))
    return bytes(out).decode("utf-8", errors="strict")


if __name__ == "__main__":
    print("Generating RSA keys (this may take a few seconds)...")
    pub, priv = rsa_keygen(512)
    message = "RSA demo: Hello, CN&S lab!"
    ct = rsa_encrypt(message, pub)
    pt = rsa_decrypt(ct, priv)
    print("n bits:", pub[0].bit_length())
    print("Public key e:", pub[1])
    print("Cipher (hex, first 32 bytes):", ct[:32].hex())
    print("Decrypted:", pt)
