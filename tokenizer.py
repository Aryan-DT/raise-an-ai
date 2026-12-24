text = "once upon a time, there was a little dog"

chars = sorted(set(text))
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}

def encode(s):
    numbers = []
    for ch in s:
        numbers.append(stoi[ch])
    return numbers

def decode(ids):
    text_out = ""
    for i in ids:
        text_out = text_out + itos[i]
    return text_out

print(len(chars), chars)
print(encode("dog"))
assert decode(encode(text)) == text
print("it works")



