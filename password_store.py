import bcrypt 


def hash_password(password):
    """Hashes a password using bcrypt and returns the hashed password."""
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed_password.decode('utf-8')
password = input("Please enter your password: ")
hashed_password = hash_password(password)

print(f"Hashed password: {hashed_password}")
