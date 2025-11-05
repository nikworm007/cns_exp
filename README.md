CNS Lab: Clean, bullet-point explanations (Experiments 2, 3_1, 3_2, 6)

This README gives short, clean, bullet-point explanations for four scripts. Each section tells you what the script does, the key ideas, the main functions, the basic steps, and how to run it.

How to run (from this folder)
- python exp2.py
- python exp3_1.py
- python exp3_2.py
- python exp6.py

General notes
- All ciphers keep only letters A–Z (uppercase) and remove spaces/punctuation unless otherwise stated.
- Examples are tiny and for learning. Do not use these for real security.


Experiment 2 — exp2.py (Product cipher)
Overview
- Goal: Combine two simple ciphers in sequence (a “product”):
  - Caesar substitution (shift letters) → then
  - Columnar transposition (reorder by keyword)
- Decryption runs the inverse order.

Key ideas
- Caesar: shift each letter by a fixed amount modulo 26.
- Columnar transposition:
  - Write text across rows under a keyword.
  - Read columns in alphabetical order of the keyword’s letters.
  - Pad with X to complete the rectangle.

Main functions
- _clean(text): keep only A–Z and uppercase.
- caesar_substitute(text, shift): apply forward shift.
- caesar_inverse(text, shift): undo by using negative shift.
- _key_order(keyword): positions of columns sorted by keyword letters.
- columnar_transpose(text, keyword, pad="X"): build matrix row-wise, read by column order.
- columnar_inverse(cipher, keyword): rebuild matrix by columns, read rows; strip trailing X.
- encrypt(plaintext, shift, keyword): Caesar then transposition.
- decrypt(ciphertext, shift, keyword): inverse pipeline.

Step-by-step (encrypt)
- Clean the plaintext.
- Shift letters by "shift" (0..25).
- Choose columns = len(clean(keyword)).
- Pad with X to fill the grid.
- Sort columns by keyword letters; read out column-by-column.

Notes / caveats
- Keyword must contain at least one letter; non-letters are ignored.
- Trailing X padding is stripped on decrypt — a real trailing X may be lost.
- Shift is normalized mod 26 (e.g., 29 == 3).

Example usage
- Input: plaintext = "WE ARE DISCOVERED. FLEE AT ONCE", shift = 3, keyword = "ZEBRA"
- Run: python exp2.py
- Output: prints plaintext, ciphertext (after both stages), and recovered text.


Experiment 3.1 — exp3_1.py (Playfair cipher)
Overview
- Goal: Implement Playfair cipher with I/J merged (standard 5×5 square).
- Supports encrypt and decrypt; includes a tiny demo.

Key ideas
- Key square (5×5) built from key text, removing duplicates; alphabet excludes J.
- Prepare digraphs (pairs):
  - Merge J→I; remove non-letters.
  - If a pair has double letters during encryption, insert X between them.
  - If odd length, pad last pair with X.
- Encryption/decryption rules:
  - Same row: shift right (encrypt) / left (decrypt).
  - Same column: shift down (encrypt) / up (decrypt).
  - Rectangle: take the other corners in same rows.

Main functions
- _prepare_key(key): clean key, merge J→I, deduplicate in order.
- _matrix25(key): build 5×5 list and a position map for letters.
- _pairs(text, for_encrypt): make digraphs with Playfair rules.
- playfair_encrypt(pt, key): produce ciphertext using the rules above.
- playfair_decrypt(ct, key): reverse the process.

Step-by-step (encrypt)
- Build key square and letter positions.
- Split text into digraphs (handle repeats/padding X).
- For each pair, apply row/column/rectangle rule.
- Join all letters (no spaces/punctuation in output).

Notes / caveats
- J is always treated as I.
- Output is uppercase and contiguous (no spaces/punct restored).
- Padding with X is a convention; original X characters are not marked specially.

Example usage
- Input: key = "NORSE GOD", plaintext = "HIDE THE GOLD IN THE TREE STUMP"
- Run: python exp3_1.py
- Output: prints key, plaintext, ciphertext, and decrypted text.


Experiment 3.2 — exp3_2.py (Vigenère cipher + simple helper)
Overview
- Goal: Provide Vigenère encrypt/decrypt with an optional helper to suggest key lengths.

Key ideas
- Vigenère shifts each letter by the position of the matching key letter (A=0..Z=25).
- The helper computes average Index of Coincidence (IC) per assumed key length.

Main functions
- _clean(s): keep A–Z only.
- _shift(ch, k) / _unshift(ch, k): move letters forward/back by k.
- vigenere_encrypt(pt, key): clean inputs; shift by repeating key.
- vigenere_decrypt(ct, key): inverse shift by repeating key.
- suggest_key_lengths(text, max_k): for k=1..max_k, split text into k slices, average IC.

Step-by-step
- Encrypt: repeat key over text; add shifts; join letters.
- Decrypt: repeat key; subtract shifts; join letters.
- Helper: compute IC for each k and return a list of (k, score).

Notes / caveats
- Only letters are kept; everything is uppercase in processing.
- Helper is heuristic; it suggests likely key lengths but does not recover the key.

Example usage
- Input: key = "LEMON", plaintext = "ATTACKATDAWN"
- Run: python exp3_2.py
- Output: prints key, plaintext, ciphertext, decrypted text, and IC scores for k up to 8.


Experiment 6 — exp6.py (Minimal RSA)
Overview
- Goal: Demonstrate RSA key generation and basic string encryption/decryption in one file.
- Uses probabilistic Miller–Rabin for primes; no padding scheme (for teaching only).

Key ideas
- Keys: choose primes p and q; n = p·q; phi = (p−1)(q−1); choose e (65537); compute d = e⁻¹ mod phi.
- Encrypt/decrypt: c = m^e mod n; m = c^d mod n.
- Strings are encoded to bytes; processed in fixed-size chunks smaller than n.

Main functions
- _miller_rabin(n, k): probabilistic primality test.
- _rand_odd(bits), _gen_prime(bits): generate odd random numbers and filter primes.
- _egcd(a, b), _inv_mod(a, m): extended GCD and modular inverse.
- rsa_keygen(bits=512, e=65537): build (n,e) and (n,d).
- _max_chunk_len(n): pick safe chunk size so integer value < n (adds 0x00 prefix on encrypt).
- rsa_encrypt(plaintext, pubkey): chunk, prefix 0x00, pow(m, e, n), concatenate blocks.
- rsa_decrypt(cipher, privkey): split blocks, pow(c, d, n), strip 0x00, decode UTF‑8.

Step-by-step
- Keygen: keep generating primes until p≠q and gcd(e, phi)=1; compute d.
- Encrypt: encode text → bytes; process in chunks; convert to int; modular exponentiation; join blocks.
- Decrypt: split to block size; modular exponentiation; strip 0x00; decode to text.

Notes / caveats
- Educational only: no padding (e.g., OAEP), so not secure for real use.
- Default key size 512-bit for speed; increase bits for stronger demo (slower).
- UTF-8 decoding errors will raise if ciphertext is corrupted or keys mismatch.

Example usage
- Run: python exp6.py
- Output: prints n bit length, public e, a hex preview of the ciphertext, and the decrypted message.
