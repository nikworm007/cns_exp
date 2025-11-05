"""
Experiment 3.1: Playfair cipher - cryptanalysis/decoding

A compact single-file implementation to build a 5x5 Playfair square from a key
(I/J merged) and encrypt/decrypt. Includes a tiny demo.

Run:  python exp3_1.py
"""
import re

ALPHA = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # J merged into I


def _prepare_key(key):
    key = re.sub(r"[^A-Za-z]", "", key).upper().replace("J", "I")
    seen = set()
    out = []
    for ch in key + ALPHA:
        if ch not in seen and ch in ALPHA:
            seen.add(ch)
            out.append(ch)
    return out  # length 25 list


def _matrix25(key):
    flat = _prepare_key(key)
    M = [flat[i:i + 5] for i in range(0, 25, 5)]
    pos = {M[r][c]: (r, c) for r in range(5) for c in range(5)}
    return M, pos


def _pairs(text, for_encrypt=True):
    t = re.sub(r"[^A-Za-z]", "", text).upper().replace("J", "I")
    pairs = []
    i = 0
    while i < len(t):
        a = t[i]
        b = t[i + 1] if i + 1 < len(t) else ("X" if for_encrypt else "X")
        if a == b and for_encrypt:
            pairs.append((a, "X"))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    if for_encrypt and len(pairs[-1]) == 2 and pairs[-1][1] == "X" and pairs[-1][0] == "X":
        pass
    return pairs


def playfair_encrypt(pt, key):
    M, pos = _matrix25(key)
    out = []
    for a, b in _pairs(pt, True):
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:  # same row
            out.append(M[ra][(ca + 1) % 5])
            out.append(M[rb][(cb + 1) % 5])
        elif ca == cb:  # same column
            out.append(M[(ra + 1) % 5][ca])
            out.append(M[(rb + 1) % 5][cb])
        else:  # rectangle
            out.append(M[ra][cb])
            out.append(M[rb][ca])
    return "".join(out)


def playfair_decrypt(ct, key):
    M, pos = _matrix25(key)
    out = []
    pairs = _pairs(ct, False)
    for a, b in pairs:
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            out.append(M[ra][(ca - 1) % 5])
            out.append(M[rb][(cb - 1) % 5])
        elif ca == cb:
            out.append(M[(ra - 1) % 5][ca])
            out.append(M[(rb - 1) % 5][cb])
        else:
            out.append(M[ra][cb])
            out.append(M[rb][ca])
    return "".join(out)


if __name__ == "__main__":
    key = "NORSE GOD"
    pt = "HIDE THE GOLD IN THE TREE STUMP"
    ct = playfair_encrypt(pt, key)
    dec = playfair_decrypt(ct, key)
    print("Key:", key)
    print("Plaintext:", pt)
    print("Ciphertext:", ct)
    print("Decrypted:", dec)
