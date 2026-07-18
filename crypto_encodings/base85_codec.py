import base64

def encode(text):
    return base64.b85encode(text.encode()).decode()

def decode(text):
    return base64.b85decode(text.encode()).decode(errors="ignore")
