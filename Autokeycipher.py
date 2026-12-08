
# Autokey Cipher Project

# 1. Key Validation
def validate_key(key):
    if not key:
        return False

    for char in key:
        if char not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":
            return False

    return True


# 2. Encryption
def encrypt(plaintext, key):
    if not validate_key(key):
        raise ValueError("Key must contain English letters only.")

    key = key.upper()
    extended_key = list(key)
    ciphertext = ""
    index = 0

    for char in plaintext:

        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":

            p = ord(char.upper()) - ord('A')
            k = ord(extended_key[index]) - ord('A')

            c = (p + k) % 26

            encrypted_char = chr(c + ord('A'))

            if char.islower():
                encrypted_char = encrypted_char.lower()

            ciphertext += encrypted_char

            extended_key.append(char.upper())
            index += 1

        else:
            ciphertext += char

    return ciphertext


# 3. Decryption
def decrypt(ciphertext, key):
    if not validate_key(key):
        raise ValueError("Key must contain English letters only.")

    key = key.upper()
    extended_key = list(key)
    plaintext = ""
    index = 0

    for char in ciphertext:

        if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":

            c = ord(char.upper()) - ord('A')
            k = ord(extended_key[index]) - ord('A')

            p = (c - k) % 26

            decrypted_char = chr(p + ord('A'))

            if char.islower():
                decrypted_char = decrypted_char.lower()

            plaintext += decrypted_char

            extended_key.append(decrypted_char.upper())
            index += 1

        else:
            plaintext += char

    return plaintext


# 4. Test Cases
def run_tests():
    test_cases = [
        ("HELLO", "K", "RLPWZ"),
        ("ATTACK", "DOG", "DHZAVD"),
        ("HELLO WORLD", "KEY", "RIJSS HZFHR"),
        ("Hello, World! 123", "ABC", "Hfnss, Hzfhr! 123"),
        ("XYZ", "Z", "WVX"),
        ("hello", "key", "rijss"),
        ("HELLO", "123", None),
        ("HELLO", "", None)
    ]



    for i, (message, key, expected) in enumerate(test_cases, 1):

        print("\nTest Case", i)
        print("Original Text:", message)
        print("Key:", key)

        try:
            encrypted = encrypt(message, key)
            decrypted = decrypt(encrypted, key)

            print("Encrypted Text:", encrypted)
            print("Recovered Text:", decrypted)

            if encrypted == expected and decrypted == message:
                print("Result: PASSED")
            else:
                print("Result: FAILED")

        except ValueError as error:
            print("Error:", error)

            if expected is None:
                print("Result: PASSED (Invalid key rejected)")
            else:
                print("Result: FAILED")


# 5. Main Menu
def main():

    while True:

        print("\n===== AUTOKEY CIPHER =====")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Run Test Cases")
        print("4. Exit")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":

                message = input("Enter plaintext: ")
                key = input("Enter key: ")

                encrypted = encrypt(message, key)
                recovered = decrypt(encrypted, key)

                print("\nOriginal Text:", message)
                print("Encrypted Text:", encrypted)
                print("Recovered Text:", recovered)

            elif choice == "2":

                message = input("Enter ciphertext: ")
                key = input("Enter key: ")

                decrypted = decrypt(message, key)

                print("\nCiphertext:", message)
                print("Decrypted Text:", decrypted)

            elif choice == "3":

                run_tests()

            elif choice == "4":

                print("Program closed.")
                break

            else:

                print("Invalid choice. Try again.")

        except ValueError as error:

            print("Error:", error)


if __name__ == "__main__":
    main()
