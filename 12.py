import nltk
nltk.download('punkt', quiet=True)
from nltk import CFG
from nltk.parse import EarleyChartParser

grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N | N
VP -> V NP | V
Det -> 'the' | 'a'
N -> 'dog' | 'cat'
V -> 'sees' | 'runs'
""")
parser = EarleyChartParser(grammar)
sent = "the dog sees a cat".split()
parses = list(parser.parse(sent))
for tree in parses:
    print(tree)
