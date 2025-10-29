import nltk
nltk.download('punkt', quiet=True)
from nltk import CFG
from nltk.parse import ChartParser

g = CFG.fromstring("""
S -> NP VP
NP -> Det N | N
VP -> V NP
Det -> 'the' | 'a'
N -> 'dog' | 'cat'
V -> 'chased' | 'saw'
""")
parser = ChartParser(g)
sent = "the dog chased a cat".split()
for tree in parser.parse(sent):
    tree.pretty_print()
