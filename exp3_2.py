"""
Experiment 3.2: Vigenere cipher - cryptanalysis/decoding

Simple single-file program with Vigenere encrypt/decrypt and a minimal
frequency aid to guess key length using Index of Coincidence (optional).

Run:  python exp3_2.py
"""

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _clean(s):
    return "".join(ch for ch in s.upper() if ch.isalpha())


def _shift(ch, k):
    return ALPHA[(ALPHA.index(ch) + k) % 26]


def _unshift(ch, k):
    return ALPHA[(ALPHA.index(ch) - k) % 26]


def vigenere_encrypt(pt, key):
    pt = _clean(pt)
    k = _clean(key)
    out = []
    for i, ch in enumerate(pt):
        out.append(_shift(ch, ALPHA.index(k[i % len(k)])))
    return "".join(out)


def vigenere_decrypt(ct, key):
    ct = _clean(ct)
    k = _clean(key)
    out = []
    for i, ch in enumerate(ct):
        out.append(_unshift(ch, ALPHA.index(k[i % len(k)])))
    return "".join(out)


# Optional helper: rough key length suggestion by Index of Coincidence

def suggest_key_lengths(text, max_k=12):
    t = _clean(text)
    def ic(s):
        n = len(s)
        if n < 2:
            return 0.0
        counts = [s.count(c) for c in ALPHA]
        num = sum(c * (c - 1) for c in counts)
        den = n * (n - 1)
        return num / den
    scores = []
    for k in range(1, max_k + 1):
        parts = [t[i::k] for i in range(k)]
        avg_ic = sum(ic(p) for p in parts) / k
        scores.append((k, round(avg_ic, 4)))
    return scores


if __name__ == "__main__":
    key = "LEMON"
    pt = "ATTACKATDAWN"
    ct = vigenere_encrypt(pt, key)
    dec = vigenere_decrypt(ct, key)
    print("Key:", key)
    print("Plaintext:", pt)
    print("Ciphertext:", ct)
    print("Decrypted:", dec)
    print("Suggested key-length IC scores:", suggest_key_lengths(ct, 8))
