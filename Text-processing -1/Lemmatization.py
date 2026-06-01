import nltk
nltk.download('wordnet')
from nltk.stem import WordNetLemmatizer
lemmetizer=WordNetLemmatizer()


'''Pos= Noun-n, Verb-v,adjective-a,adverb-r'''
words=["eating","eats","going","historical","Programs","Programming"]

for word in words:
    print(word+ "---->"+lemmetizer.lemmatize(word,pos='v')) # if pos not privided it assume it noun
