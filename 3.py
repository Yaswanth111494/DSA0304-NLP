import nltk
for pkg in ['punkt', 'punkt_tab', 'averaged_perceptron_tagger', 'wordnet']:
    try:
        nltk.data.find(f'tokenizers/{pkg}')
    except LookupError:
        nltk.download(pkg, quiet=True)

from nltk import word_tokenize, pos_tag
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet

def pos_to_wordnet(tag):
    if tag.startswith('J'): return wordnet.ADJ
    if tag.startswith('V'): return wordnet.VERB
    if tag.startswith('N'): return wordnet.NOUN
    if tag.startswith('R'): return wordnet.ADV
    return wordnet.NOUN

text = "The children are playing happily in the gardens"
tokens = word_tokenize(text)
tags = pos_tag(tokens)
lemmatizer = WordNetLemmatizer()
analysis = [(w, t, lemmatizer.lemmatize(w, pos=pos_to_wordnet(t))) for w, t in tags]
print(analysis)
