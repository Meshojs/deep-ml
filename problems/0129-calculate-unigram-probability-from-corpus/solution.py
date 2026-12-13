def unigram_probability(corpus: str, word: str) -> float:
    c = 0
    for wrd in corpus.split():
       if word == wrd:
           c+=1

    return c / len(corpus.split())