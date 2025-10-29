# pos_tagging_nltk.py
import nltk
nltk.download('punkt', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)

from nltk import word_tokenize, pos_tag

sent = "Time flies like an arrow; fruit flies like a banana."
tokens = word_tokenize(sent)
tags = pos_tag(tokens)
print(tags)
