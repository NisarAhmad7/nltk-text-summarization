
import nltk
from nltk.tokenize import sent_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords
from heapq import nlargest

def prepeoce(text):

    sentinces = sent_tokenize(text)

    stemmer = PorterStemmer()
    stop_words = set(stopwords.words('english'))


    words = []

    for sentince in sentinces:
        for word in nltk.word_tokenize(sentince.lower()):
            if word not in stop_words and word.isalpha():
                words.append(stemmer.stem(word))

    return words, sentinces

