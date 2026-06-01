import nltk

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer

stemmer = SnowballStemmer('english')
stop_words = set(stopwords.words('english'))

paragraph = """
Natural Language Processing is a field of artificial intelligence that focuses on enabling computers to understand, interpret, and generate human language. It is used in various applications such as chatbots, machine translation, sentiment analysis, speech recognition, and text summarization. NLP combines techniques from linguistics, computer science, and machine learning to process large amounts of textual data efficiently.
"""

sentences = nltk.sent_tokenize(paragraph)

for i in range(len(sentences)):
    words = nltk.word_tokenize(sentences[i])

    words = [stemmer.stem(word)
             for word in words
             if word.lower() not in stop_words]

    sentences[i] = " ".join(words)

print(sentences)