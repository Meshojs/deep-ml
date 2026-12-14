import re

def tokenize(vocab : dict, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """
    pattern = r'([,.:;?_!"()\']|--|\s)'


    encoded = []
    if mode == "encode":

        text = re.split(pattern, text)
        text = [t for t in text if t != ""]
        text = [t for t in text if t != " "]

        for word in text:
            if word not in vocab.keys():
                word = "<|unk|>"

            encoded.append(vocab[word])

        return encoded

    decoded = []
    if mode == "decode":
        vocab = {id:tok for id,tok in enumerate(vocab)}
        for id in text:
            decoded.append(vocab[id])

        d = " ".join(decoded)
        return re.sub(r'\s+([,.:;?!"()\'])', r'\1', d)