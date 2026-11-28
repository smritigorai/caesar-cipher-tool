# Caesar Cipher Encryption Tool

A simple command-line Python tool that encrypts and decrypts text using the Caesar cipher. Enter a message and a shift key to encrypt it, then enter a decryption key to check whether the original message can be recovered.

## Technologies Used

- Python 3 (standard library only, no external packages)

## Features

- Encrypts messages using a custom shift key
- Decrypts messages using a separate decryption key
- Preserves uppercase and lowercase letters
- Leaves numbers, spaces and symbols unchanged
- Verifies whether decryption matched the original message
- Runs in a loop so you can try multiple messages

## Setup Instructions

1. Make sure Python 3.6 or higher is installed:

   ```bash
   python --version
   ```

2. Clone this repository:

   ```bash
   git clone https://github.com/smritigorai/caesar-cipher-tool.git
   cd caesar-cipher-tool
   ```

3. Install dependencies (none are needed, but the file is included for completeness):

   ```bash
   pip install -r requirements.txt
   ```

4. Run the program:

   ```bash
   python caesar_cipher.py
   ```

## How to Use

1. Enter the message you want to encrypt.
2. Enter an encryption shift key (an integer, e.g. `3`).
3. View the encrypted message.
4. Enter a decryption shift key. Use the same number to recover the original message.
5. Choose `yes` to continue or anything else to exit.

## Example

```
Enter your message: Hello, World!
Enter encryption shift key: 3

Encrypted Message : Khoor, Zruog!

Enter decryption shift key: 3

Decrypted Message : Hello, World!
SUCCESS: Decryption completed successfully!
```

## Project Structure

```
.
├── caesar_cipher.py
├── requirements.txt
└── README.md
```

## GitHub Repository Link

https://github.com/smritigorai/caesar-cipher-tool

## Author

Smriti Gorai
