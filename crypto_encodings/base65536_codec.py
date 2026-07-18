import base65536

def encode(text):
    return base65536.encode(text.encode())

def decode(text):
    return base65536.decode(text).decode(errors="ignore")
