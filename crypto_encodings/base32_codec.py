import base64

def encode(text):
    return base64.b32encode(text.encode()).decode()

def decode(text):
    return base64.b32decode(text.encode()).decode(errors="ignore")
