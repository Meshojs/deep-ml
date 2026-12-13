
import re

def encode(text, vocab):
    res = re.split(r'([,.:;?_!"()\']|--|\s)', text)
    res = [t.strip() for t in res if t.strip()]
    z = []
    for word in res:
        z.append(vocab[word])
    return z


def decode(ids, vocab) -> str:
    inv = {idx: tok for tok, idx in vocab.items()}
    text = " ".join(inv[i] for i in ids)
    return re.sub(r'\s+([,.:;?_!"()\'])', r'\1', text)
