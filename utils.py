import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('punkt')
nltk.download('stopwords')

stop_words = set(stopwords.words('english'))
stem = PorterStemmer()
def preprocess(text):
  text = re.sub(r'[^\w\s]', " ", text)
  text = re.sub(r'\d+'," ",text)
  text  =  re.sub(r'\s+'," ",text)

  clean_text = []
  for token in nltk.word_tokenize(text):
     if(token.lower() not in stop_words):
        word = stem.stem(token.lower())
        clean_text.append(word)
  return " ".join(clean_text)
