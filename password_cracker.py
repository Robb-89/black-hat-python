import hashlib

wordlist = "/Users/robert/Code/black-hat-python/passwords.txt"

print("Starting password cracker...")

print(f"Using wordlist: {wordlist}")

print(f"Please input the hashed password you want to crack (SHA-256): ")
hashed_password = input().strip()

print(f"Cracking hash: {hashed_password}")

def hash_string(input_string):
    """Hashes a string using SHA-256 and returns the hexadecimal digest."""
    sha256_hash = hashlib.sha256()
    sha256_hash.update(input_string.encode('utf-8'))
    return sha256_hash.hexdigest()
with open(wordlist, "r") as f:
    wordlist = f.read().splitlines()

for word in wordlist:
    hashed_word = hash_string(word)
    if hashed_word == hashed_password:
        print(f"Password found: {word}")
        break
else:
    print("Password not found in wordlist.")
    