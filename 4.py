def pluralize(noun):
    if noun.endswith(('s','x','z','ch','sh')):
        return noun + 'es'
    if noun.endswith('y') and len(noun) > 1 and noun[-2] not in 'aeiou':
        return noun[:-1] + 'ies'
    return noun + 's'

nouns = ["cat","bus","box","baby","church","boy"]
print({n: pluralize(n) for n in nouns})
