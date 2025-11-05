"""
Experiment 2: Product cipher using Substitution + Transposition

Single-file Python program that does:
1) Caesar substitution (shift), then
2) Columnar transposition (keyword)
Also supports decryption (inverse order).
Run:  python exp2.py
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _clean(text):
    return "".join(ch for ch in text.upper() if ch.isalpha())


def caesar_substitute(text, shift):
    text = _clean(text)
    s = shift % 26
    return "".join(ALPHABET[(ALPHABET.index(ch) + s) % 26] for ch in text)


def caesar_inverse(text, shift):
    return caesar_substitute(text, -shift)


def _key_order(keyword):
    # Order of columns by alphabetical order of keyword
    pairs = sorted([(ch, i) for i, ch in enumerate(_clean(keyword))])
    order = [None] * len(pairs)
    for rank, (_, original_index) in enumerate(pairs):
        order[rank] = original_index
    return order


def columnar_transpose(text, keyword, pad="X"):
    text = _clean(text)
    ncol = len(_clean(keyword))
    if ncol == 0:
        raise ValueError("Keyword must contain letters")
    nrow = (len(text) + ncol - 1) // ncol  # ceil(len/ncol)
    padded = text.ljust(nrow * ncol, pad)
    matrix = [list(padded[r * ncol:(r + 1) * ncol]) for r in range(nrow)]
    order = _key_order(keyword)
    out = []
    for col in order:
        for r in range(nrow):
            out.append(matrix[r][col])
    return "".join(out)


def columnar_inverse(cipher, keyword):
    cipher = _clean(cipher)
    ncol = len(_clean(keyword))
    if ncol == 0:
        raise ValueError("Keyword must contain letters")
    nrow = (len(cipher) + ncol - 1) // ncol
    order = _key_order(keyword)
    matrix = [[None] * ncol for _ in range(nrow)]
    idx = 0
    for col in order:
        for r in range(nrow):
            matrix[r][col] = cipher[idx]
            idx += 1
    out = []
    for r in range(nrow):
        out.extend(matrix[r])
    return "".join(out).rstrip("X")


def encrypt(plaintext, shift, keyword):
    return columnar_transpose(caesar_substitute(plaintext, shift), keyword)


def decrypt(ciphertext, shift, keyword):
    return caesar_inverse(columnar_inverse(ciphertext, keyword), shift)


if __name__ == "__main__":
    pt = "WE ARE DISCOVERED. FLEE AT ONCE"
    shift = 3
    key = "ZEBRA"
    ct = encrypt(pt, shift, key)
    rt = decrypt(ct, shift, key)
    print("Plaintext:", pt)
    print("Ciphertext:", ct)
    print("Recovered:", rt)
