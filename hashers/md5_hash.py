import hashlib

def generate(text):
    return hashlib.md5(text.encode()).hexdigest()
