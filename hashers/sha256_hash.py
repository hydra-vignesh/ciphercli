import hashlib

def generate(text):
    return hashlib.sha256(text.encode()).hexdigest()
