# Single-byte XOR decryption tool

def parse_key(raw_key: str) -> int:
    raw_key = raw_key.strip()
    if not raw_key:
        raise ValueError("Key cannot be empty.")

    # Try decimal or hex (e.g. 42 or 0x2a) first, then fall back to a single ASCII char
    try:
        key = int(raw_key, 0)
    except ValueError:
        if len(raw_key) == 1:
            key = ord(raw_key)
        else:
            raise ValueError("Enter a number from 0-255, hex (0x..), or a single character.")

    if not 0 <= key <= 255:
        raise ValueError("Single-byte XOR key must be between 0 and 255.")

    return key


def xor_decrypt(ciphertext_hex: str, key: int) -> str:
    # Remove spaces/newlines in case the hex string was copied across multiple lines
    cleaned_hex = "".join(ciphertext_hex.split())
    if not cleaned_hex:
        raise ValueError("Ciphertext cannot be empty.")

    # Convert the hex string into raw bytes, then XOR each byte with the key
    ciphertext_bytes = bytes.fromhex(cleaned_hex)
    plaintext_bytes = bytes(byte ^ key for byte in ciphertext_bytes)

    # Decode as UTF-8, replacing invalid byte sequences if a wrong key is tested
    return plaintext_bytes.decode("utf-8", errors="replace")


def main() -> None:
    try:
        raw_key = input("Enter XOR key: ")
        key = parse_key(raw_key)

        ciphertext_hex = input("Enter ciphertext (HEX): ")
        plaintext = xor_decrypt(ciphertext_hex, key)

        print(f"\nDecrypted message: {plaintext}")
    except ValueError as err:
        print(f"\nError: {err}")


if __name__ == "__main__":
    main()
