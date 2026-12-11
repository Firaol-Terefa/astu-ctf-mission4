# Simple single-byte XOR decryption script for Mission 4

# get the XOR key from the user
key_input = input("Enter XOR key: ").strip()

# support decimal (e.g. 42), hex (e.g. 0x2a), or a single character (e.g. *)
if key_input.lower().startswith("0x"):
    try:
        key = int(key_input, 16)
    except ValueError:
        print("Invalid hex key.")
        exit()
elif key_input.isdigit():
    key = int(key_input)
elif len(key_input) == 1:
    key = ord(key_input)
else:
    print("Invalid key. Enter a number from 0-255, a hex value (0x..), or one character.")
    exit()

if key < 0 or key > 255:
    print("Key must be between 0 and 255.")
    exit()

# get the encrypted hex string and strip out any spaces
hex_text = input("Enter ciphertext (HEX): ").replace(" ", "").strip()

# convert the hex string into raw bytes
try:
    cipher_bytes = bytes.fromhex(hex_text)
except ValueError:
    print("Invalid hex ciphertext.")
    exit()

# XOR each byte with the key to recover the original bytes
plain_bytes = bytearray()
for b in cipher_bytes:
    plain_bytes.append(b ^ key)

# convert the decrypted bytes back to text and show the result
message = plain_bytes.decode("utf-8", errors="replace")
print(f"\nDecrypted message: {message}")
