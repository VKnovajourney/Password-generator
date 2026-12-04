import secrets
import string

letter = string.ascii_lowercase
letters = string.ascii_uppercase
digits =string.digits
special =string.punctuation
all_chars = letter+letters+digits+special

print("=============Generate Password=============")
def generate_password(length: int) -> str:
    """Generate a cryptographically secure random password."""
    if length < 8:
        raise ValueError("Password length must be at least 8.")
    # raise ValueError(...) immediately stops running the 
    # function and throws a ValueError containing that message, 
    # instead of continuing and returning a weak or broken password.
    # ValueError is Python's standard exception for when an argument has the 
    # right type (an int), but an invalid value (< 8).
    pools = (
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation,
    )
    all_chars = "".join(pools)
    chars = [secrets.choice(pool) for pool in pools]
    chars.extend(secrets.choice(all_chars) for _ in range(length - len(pools)))

    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


# Python type hints (also called type annotations, added in Python 3.5):

# length: int — indicates that the length parameter is expected to be an integer (int).
# -> str — indicates that the function returns a string (str).
# : — the standard colon ending the def function header.

def get_valid_length(min_length: int = 8) -> int:
    """Prompt the user until a valid integer length is provided."""
    while True:
        raw = input(f"Enter the length required (min {min_length}): ").strip()
        try:
            length = int(raw)
            if length < min_length:
                print(f"Please enter a number >= {min_length}.")
                continue
            return length
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main() -> None:
    print("============= Generate Password =============")
    length = get_valid_length()
    password = generate_password(length)
    print(f"Password : {password}\nLength : {len(password)}")


if __name__ == "__main__":
    main()

# __name__ is a special built-in variable that Python 
# automatically sets for every file:

# If you run a Python file directly (e.g., python my_script.py), 
# Python sets __name__ = "__main__" inside that script.

# If the file is imported as a module into another script, 
# __name__ is set to the module's name (e.g., "my_script").
# When another file imports it (e.g., import generator or 
# from generator import generate_password),
# Python sets __name__ to "generator" (the file's name).