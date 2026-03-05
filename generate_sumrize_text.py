import nltk
from nltk.stem import PorterStemmer
from heapq import nlargest


def generate_summary(words, sentences):

    # get the count of freuency of each word in the text 
    freq_word = nltk.FreqDist(words)


    # get the top 10 most frequent words in the text

    top_words = [word[0] for word in freq_word.most_common(10)]

    # creat a summary by selecting the 3 sentinces wit the most  frequent words 

    summary = []
    stemmer = PorterStemmer()

    for sentince in sentences:
        sentince_words = nltk.word_tokenize(sentince.lower())
        sentence_score = 0

        for word in sentince_words:

            if stemmer.stem(word) in top_words:
                sentence_score +=1
        summary.append((sentince, sentence_score))
    

    # print the summary :

    top_sentences = nlargest(3, summary, key=lambda x: x[1])
    final_summary = " ".join([sentence[0] for sentence in top_sentences])

    return final_summary
