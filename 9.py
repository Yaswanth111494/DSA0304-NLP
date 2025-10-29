import nltk
nltk.download('punkt', quiet=True)
from nltk import RegexpTagger, word_tokenize

patterns = [
    (r'.*ing$', 'VBG'),
    (r'.*ed$', 'VBD'),
    (r'.*es$', 'VBZ'),
    (r'^[A-Z].*$', 'NNP'),
    (r'\d+$', 'CD'),
    (r'.*', 'NN')
]
tagger = RegexpTagger(patterns)
print(tagger.tag(word_tokenize("John is running fast 100 meters".lower())))
