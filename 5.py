import nltk
nltk.download('punkt', quiet=True)
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

ps = PorterStemmer()
words = word_tokenize("running runs runner easily fairly")
print({w: ps.stem(w) for w in words})
