import random
import string

class User:
    def __init__(self, user_id, name, password):
        self.details = (user_id, name, password)

    def display(self):
        print("User Details (Tuple):", self.details)

def generate_password(words, length=10):
    try:
        if length <= 8:
            raise ValueError("Password length must be greater than 8")

        base = ''.join(words)

        characters = (
            string.ascii_letters +
            string.digits +
            string.punctuation
        )

        password = list(base)

        while len(password) < length:
            password.append(random.choice(characters))

        random.shuffle(password)

        return ''.join(password)

    except Exception as e:
        print("Error:", e)
        return None

try:
    user_id = int(input("Enter User ID: "))
    name = input("Enter Name: ")
    words = input("Enter some words (space separated): ").split()
    length = int(input("Enter password length (>8): "))

    password = generate_password(words, length)

    if password:
        user = User(user_id, name, password)
        print("\nGenerated Password:", password)
        user.display()

except ValueError:
    print("Invalid input! Please enter correct values.")
except Exception as e:
    print("Unexpected error:", e)
