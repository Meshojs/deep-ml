def fim_transform(tokens: list, i: int, j: int) -> list:
    """
    Apply Fill-in-the-Middle (PSM) transformation to a token sequence.

    Args:
        tokens: list of token strings representing the document
        i: index where prefix ends / middle begins
        j: index where middle ends / suffix begins

    Returns:
        Transformed list of tokens in PSM format with special tokens.
    """
    # Your code here

    res = ["<PRE>"]
    res.append(tokens[0:i])

    res.append("<SUF>")

    res.append(tokens[j:])
    res.append("<MID>")

    res.append(tokens[i:j])

    res.append("<EOT>")


    flat = []
    for t in res:
        if isinstance(t, list):
            flat.extend(t)
        else:
            flat.append(t)

    return flat