# XOR Decryption Tool (Mission 4)

A small Python script written for the ASTU Excellence Club Cybersecurity Bootcamp (Mission 4 – XOR: The Missing Key). It takes a single-byte XOR key and a hex-encoded ciphertext from standard input, converts the hex string into bytes, XORs each byte with the key, and prints the decrypted text.

## Requirements

- Python 3.x (uses only the standard library, no extra packages needed)

## How to Run

1. Open a terminal in this folder.
2. Run the script:

```bash
python xor_decrypt.py
```

3. Enter the XOR key when prompted (decimal like `42`, hex like `0x2a`, or a single character like `*`), then paste the ciphertext in hexadecimal format.

## How Single-Byte XOR Works

XOR (exclusive OR) compares two bits and outputs `1` only when the bits are different (`0 ^ 1 = 1`, `1 ^ 0 = 1`, `0 ^ 0 = 0`, `1 ^ 1 = 0`). In single-byte XOR encryption, every byte of the plaintext is XORed against the same 8-bit key byte:

```
ciphertext_byte = plaintext_byte ^ key
```

Because XOR is its own inverse (`(A ^ B) ^ B = A`), running the exact same operation on the ciphertext with the same key recovers the original plaintext byte:

```
plaintext_byte = ciphertext_byte ^ key
```

## Example Runs

### Example 1 (key = 15)

```text
Enter XOR key: 15
Enter ciphertext (HEX): 676a6363602f78607d636b

Decrypted message: hello world
```

### Example 2 (key = 73 / 0x49)

```text
Enter XOR key: 73
Enter ciphertext (HEX): 2a302b2c3b25282b697b797b7f

Decrypted message: cyberlab 2026
```

### Example 3 (Mission 4 Challenge)

Running the tool with key `42` (`0x2a`) on the Mission 4 ciphertext recovers the flag:

```text
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357

Decrypted message: astuEC{xor_needs_a_key}
```
