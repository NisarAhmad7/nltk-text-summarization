
# Text Summarization using NLP (Extractive Approach)

## Project Overview
This project implements an **Extractive Text Summarization** system using Natural Language Processing (NLP) techniques.  
The model selects the most important sentences from a given text based on word frequency analysis.

The goal is to automatically reduce long texts into concise summaries while preserving key information.


## Features
- Sentence Tokenization
- Stopword Removal
- Word Stemming (Porter Stemmer)
- Word Frequency Analysis
- Sentence Ranking
- Top-N Sentence Extraction


## Technologies Used
- Python
- NLTK
- Heapq
- Frequency Distribution (nltk.FreqDist)



## Project Structure:

    Text-Summarization/
    │
    ├── preprocessing.py
    ├── generate_summary.py
    ├── main.py
    ├── requirements.txt




## How It Works

### 1-Text Preprocessing
- Tokenize text into sentences
- Remove stopwords
- Apply stemming
- Extract meaningful words

### 2-Word Frequency Calculation
- Calculate frequency of each word
- Select top 10 most frequent words

### 3-Sentence Scoring
- Score each sentence based on presence of top frequent words

### 4-Summary Generation
- Select top 3 highest scoring sentences
- Combine them into final summary

## Project Output

![Project Result](images/result.png)
![Project Result](images/reslut2.png)


## Example

### Input:
5 sentences about Artificial Intelligence.

### Output:
Top 3 most important sentences selected based on frequency ranking.



## How to Run

1. Install dependencies:

    ```bash
    pip install nltk

2. Run the Project :
    python main.py

