
def xor_cipher(data, key):
    result = []

    for i in range(len(data)):
        value = data[i] ^ key[i % len(key)]
        result.append(value)

    return bytes(result)


message = input("Enter the message: ")
shared_key = input("Enter the shared key: ")

if not shared_key:
    print("Shared key cannot be empty.")

else:
    plaintext = message.encode()
    key = shared_key.encode()

    # Encryption
    encrypted = xor_cipher(plaintext, key)

    print("\nOriginal Message:", message)
    print("Encrypted Data:", encrypted.hex())

    # Captured data without the key
    print("\nCaptured Data:", encrypted.hex())
    print("Without the key, original data cannot be directly read.")

    # Decryption
    decrypted = xor_cipher(encrypted, key)

    print("\nDecrypted Message:", decrypted.decode())
