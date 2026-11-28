while True:

    print("\n===================================")
    print("      CAESAR CIPHER ENCRYPTION TOOL")
    print("===================================")

    # Take message input
    message = input("\nEnter your message: ")

    # Take encryption shift key
    encrypt_shift = int(input("Enter encryption shift key: "))

    # Encryption function
    def encrypt(text, key):

        encrypted_text = ""

        for char in text:

            if char.isupper():

                new_char = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
                encrypted_text += new_char

            elif char.islower():

                new_char = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
                encrypted_text += new_char

            else:

                encrypted_text += char

        return encrypted_text

    # Decryption function
    def decrypt(text, key):

        decrypted_text = ""

        for char in text:

            if char.isupper():

                new_char = chr((ord(char) - ord('A') - key) % 26 + ord('A'))
                decrypted_text += new_char

            elif char.islower():

                new_char = chr((ord(char) - ord('a') - key) % 26 + ord('a'))
                decrypted_text += new_char

            else:

                decrypted_text += char

        return decrypted_text

    # Perform encryption
    encrypted_message = encrypt(message, encrypt_shift)

    # Display encrypted message
    print("\n========== ENCRYPTION RESULT ==========")
    print("Original Message  :", message)
    print("Encryption Key    :", encrypt_shift)
    print("Encrypted Message :", encrypted_message)

    # Take separate decryption shift key
    decrypt_shift = int(input("\nEnter decryption shift key: "))

    # Perform decryption
    decrypted_message = decrypt(encrypted_message, decrypt_shift)

    # Display decryption result
    print("\n========== DECRYPTION RESULT ==========")
    print("Encrypted Message :", encrypted_message)
    print("Decryption Key    :", decrypt_shift)
    print("Decrypted Message :", decrypted_message)

    # Verify the decrypted message
    if decrypted_message == message:

        print("\nSUCCESS: Decryption completed successfully!")
        print("The original message has been recovered.")

    else:

        print("\nWARNING: Incorrect decryption key!")
        print("The decrypted message does not match the original message.")

    print("=======================================")

    # Ask user to continue
    choice = input("\nDo you want to continue? (yes/no): ")

    if choice.lower() != "yes":

        print("\nThank you for using Caesar Cipher Tool!")

        break
