# Password Generator

A simple, lightweight Python CLI script for generating cryptographically secure random passwords.

## Features

- Uses Python's built-in `secrets` module (`secrets.choice` and `secrets.SystemRandom().shuffle`) for cryptographically strong random character selection.
- Guarantees at least one character from each category:
  - Lowercase letters (`a-z`)
  - Uppercase letters (`A-Z`)
  - Digits (`0-9`)
  - Special characters (`string.punctuation`)
- Interactive prompt with input validation (requires a whole number and enforces a minimum length of 8).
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

3. Enter the desired password length (minimum 8) when prompted.

### Example Output

![Example Output](assets/example-output.png)

```text
============= Generate Password =============
Enter the length required (min 8): 3
Please enter a number >= 8.
Enter the length required (min 8): 4
Please enter a number >= 8.
Enter the length required (min 8): 8
Password : I1)r\2&A
Length : 8
```

## Project Structure

```text
Password-generator/
├── assets/
│   └── example-output.png   # Example terminal output screenshot
├── generator.py             # Main password generator script
└── README.md                # Project documentation
```
