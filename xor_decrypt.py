
# XOR Decryption Tool

# Get the XOR key and ciphertext from the user
key = int(input("Enter XOR key: "))
ciphertext_hex = input("Enter ciphertext (HEX): ")

try:
    # Convert hexadecimal text into bytes
    ciphertext = bytes.fromhex(ciphertext_hex)

    # Decrypt each byte using the XOR key
    plaintext = bytes(byte ^ key for byte in ciphertext)

    # Convert decrypted bytes into readable text
    message = plaintext.decode("utf-8")

    # Display the decrypted message
    print("\nDecrypted message:", message)

except ValueError:
    print("Error: Enter a valid key and hexadecimal ciphertext.")

except UnicodeDecodeError:
    print("Error: The result is not valid UTF-8 text.")
