import hashlib 

def hash_string(input_string):
    """Hashes a string using SHA-256 and returns the hexadecimal digest."""
    sha256_hash = hashlib.sha256()
    sha256_hash.update(input_string.encode('utf-8'))
    return sha256_hash.hexdigest()

string_to_hash = input("Enter a string to hash: ")
hashed_string = hash_string(string_to_hash)
print(f"SHA-256 hash of '{string_to_hash}': {hashed_string}")
