# Password Generator

A simple, lightweight Python CLI script for generating cryptographically secure random passwords.

## Features

- Uses Python's built-in `secrets` module for cryptographically strong random character selection.
- Generates passwords using a combination of:
  - Lowercase letters (`a-z`)
  - Uppercase letters (`A-Z`)
  - Digits (`0-9`)
  - Special characters (`string.punctuation`)
- Interactive prompt for custom password length.
- Zero external dependencies (uses only the Python standard library).

## Prerequisites

- Python 3.x

## Usage

1. Clone the repository:

   ```bash
   git clone https://github.com/VKnovajourney/Password-generator.git
   cd Password-generator
   ```

2. Run the script:

   ```bash
   python generator.py
   ```

3. Enter the desired password length when prompted.

### Example Output

```text
=============Generate Password=============
Enter the length required : 16
Password :  k8#P!v2Qx9@Lm$4Z
length :  16
```

## Project Structure

```text
Password-generator/
├── generator.py   # Main password generator script
└── README.md      # Project documentation
```
