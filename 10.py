GRAMMAR = {
    'S': [['NP','VP']],
    'NP': [['Det','N'], ['N']],
    'VP': [['V','NP'], ['V']],
    'Det': [['the'], ['a']],
    'N': [['dog'], ['cat'], ['park']],
    'V': [['sees'], ['runs']]
}

def parse(symbols, tokens):
    if not symbols and not tokens: return True
    if not symbols: return False
    sym = symbols[0]
    if sym not in GRAMMAR:
        if tokens and tokens[0] == sym:
            return parse(symbols[1:], tokens[1:])
        return False
    for prod in GRAMMAR[sym]:
        if parse(prod + symbols[1:], tokens):
            return True
    return False

print(parse(['S'], "the dog sees a cat".split()))
print(parse(['S'], "dog runs".split()))
