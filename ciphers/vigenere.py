def encrypt(text, key):
    result = ""
    key = key.lower()
    j = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[j % len(key)]) - 97
            base = ord('a') if c.islower() else ord('A')
            result += chr((ord(c) - base + shift) % 26 + base)
            j += 1
        else:
            result += c
    return result

def decrypt(text, key):
    result = ""
    key = key.lower()
    j = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[j % len(key)]) - 97
            base = ord('a') if c.islower() else ord('A')
            result += chr((ord(c) - base - shift) % 26 + base)
            j += 1
        else:
            result += c
    return result
