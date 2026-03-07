import nltk
from nltk.corpus import stopwords
from preproce import prepeoce
from generate_sumrize_text import generate_summary




def main(text):
    nltk.download('stopwords')
    nltk.download('punkt')

    words , sentences = prepeoce(text=text)

    sentince = generate_summary(words=words, sentences=sentences)

    print(sentince)



if __name__=='__main__':
    text = """
    Artificial intelligence is transforming modern industries. 
    It allows machines to learn from data and make intelligent decisions. 
    Many companies use AI to automate complex tasks. 
    This technology improves efficiency and reduces human error. 
    AI is widely used in healthcare, finance, and education.
    """

    main(text)