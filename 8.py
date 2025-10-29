import nltk
nltk.download('brown', quiet=True)
from nltk.corpus import brown
from collections import defaultdict, Counter

train_sents = brown.tagged_sents()[:5000]  # small training set
word_tag_counts = defaultdict(Counter)
for sent in train_sents:
    for w,t in sent:
        word_tag_counts[w.lower()][t] += 1

most_likely = {w: tags.most_common(1)[0][0] for w,tags in word_tag_counts.items()}

def tag_sentence(words):
    return [(w, most_likely.get(w.lower(), 'NN')) for w in words]

print(tag_sentence("Time flies like an arrow .".split()))
