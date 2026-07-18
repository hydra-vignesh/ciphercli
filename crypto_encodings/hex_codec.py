def encode(text):
    return text.encode().hex()

def decode(text):
    return bytes.fromhex(text).decode(errors="ignore")
