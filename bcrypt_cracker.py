import bcrypt


def check_password(password, hashed_password):
    """Return True if `password` matches the bcrypt `hashed_password`."""
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))


wordlist_file = "passwords.txt"

with open(wordlist_file, "r") as f:
    passwords = [line.strip() for line in f]

target_hash = input("Enter the bcrypt hash to crack: ").strip()

for word in passwords:
    if check_password(word, target_hash):
        print(f"Password found: {word}")
        break
else:
    print("Password not found in wordlist.")