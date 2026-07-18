import codecs

def rot13(text):
    return codecs.encode(text, 'rot_13')

def rot47(text):
    result = ""
    for c in text:
        if 33 <= ord(c) <= 126:
            result += chr(33 + ((ord(c) + 14) % 94))
        else:
            result += c
    return result
