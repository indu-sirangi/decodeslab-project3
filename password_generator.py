import string
import secrets


def generate_password(length):
    """
    Generate a secure random password.
    """
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ''.join(
        secrets.choice(characters)
        for _ in range(length)
    )

    return password


def main():
    print("=" * 40)
    print("   ENTERPRISE PASSWORD GENERATOR")
    print("=" * 40)

    try:
        length = int(input("Enter password length: "))

        password = generate_password(length)

        print("\nGenerated Secure Password:")
        print(password)

    except ValueError as error:
        print(f"Error: {error}")

    except Exception as error:
        print(f"Unexpected Error: {error}")


if __name__ == "__main__":
    main()