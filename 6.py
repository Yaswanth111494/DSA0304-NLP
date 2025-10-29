import random
from collections import defaultdict

corpus = "the dog barks loudly . the dog runs fast .".split()
bigrams = defaultdict(list)
for a, b in zip(corpus, corpus[1:]):
    bigrams[a].append(b)

def generate(start, length=10):
    w = start
    output = [w]
    for _ in range(length-1):
        choices = bigrams.get(w)
        if not choices: break
        w = random.choice(choices)
        output.append(w)
    return ' '.join(output)

print(generate("the", 8))
