# Mission 04 - XOR: The Missing Key

This repository contains my solution and Python decryption tool for Mission 04 of the ASTU Excellence Club Cybersecurity Bootcamp.

## How I Solved Mission 04

The challenge gave me this hex ciphertext encrypted with a single-byte XOR key:

```
4b595e5f6f695152455875444f4f4e59754b75414f5357
```

Since a single byte only has 256 possible values (0 to 255), I tested all of them in Python and checked which key produced text starting with `astuEC{`. Key `42` (`0x2a`, or `*` in ASCII) gave the readable flag:

```
astuEC{xor_needs_a_key}
```

### Step Screenshot (Finding the Key)

![Mission 4 XOR key search](screenshots/step4_mission4_xor_key.png)

## How XOR Encryption Works

XOR (exclusive OR) compares two bits and gives `1` when the bits are different and `0` when they are the same. In single-byte XOR encryption, each byte of the plaintext is XORed with the same 8-bit key byte:

`ciphertext_byte = plaintext_byte ^ key`

What makes XOR useful here is that it is reversible with the exact same operation. If you XOR a value with the same key twice, the key cancels itself out (`(A ^ K) ^ K = A`), so applying the key to the ciphertext gives back the original plaintext.

## Running the XOR Decryption Tool

You only need Python 3 installed (no external libraries).

1. Open a terminal inside this folder.
2. Run:

```bash
python xor_decrypt.py
```

3. Type the XOR key when asked (you can enter a number like `42`, hex like `0x2a`, or a single character like `*`), then paste the hex ciphertext.

## Test Examples

Here are a few runs I tested with different keys and ciphertexts:

Test 1 (key = 15):
```text
Enter XOR key: 15
Enter ciphertext (HEX): 676a6363602f78607d636b

Decrypted message: hello world
```

Test 2 (key = 73):
```text
Enter XOR key: 73
Enter ciphertext (HEX): 2a302b2c3b25282b697b797b7f

Decrypted message: cyberlab 2026
```

Test 3 (Mission 04 ciphertext with key = 42):
```text
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357

Decrypted message: astuEC{xor_needs_a_key}
```

### Step Screenshot (Testing `xor_decrypt.py`)

![XOR tool test runs](screenshots/step5_mission4_tool_tests.png)
