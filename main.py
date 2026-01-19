import token
import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer 

#Input text
text = ("My friend is My Quyen who is so humorous and beautiful. Her email is my_quynpham8386@gmail.com. She loves children, as she wants to become a teacher. We usually learn together at the coffee shop.") 
print("Original Text:\n", text)
print("-" * 60) 
#tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("-" * 60)
#lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercased Tokens:\n", lower_tokens)
print("-" * 60) 
#stopword removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("Tokens after Stopword Removal:\n", filtered_tokens)
print("-" * 60)
#lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in filtered_tokens]
print("Lemmatized Tokens:\n", lemmatized_tokens)
print("-" * 60)
#punctuation removal
punctuation_tokens = [token for token in lemmatized_tokens if token not in string.punctuation]
print("Tokens after Punctuation Removal:\n", punctuation_tokens)
print("-" * 60)
#Text Normalization Function
def normalize_text(input_text):
    # Tokenization
    tokens = word_tokenize(input_text)
    # Lowercasing
    lower_tokens = [token.lower() for token in tokens]
    # Stopword Removal
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [token for token in lower_tokens if token not in stop_words]
    # Lemmatization
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token) for token in filtered_tokens]
    # Punctuation Removal
    punctuation_tokens = [token for token in lemmatized_tokens if token not in string.punctuation]
    return punctuation_tokens
#Example usage of normalization function
normalized_tokens = normalize_text(text)
print("Normalized Tokens from Function:\n", normalized_tokens) 
print("-" * 60)
print("-" * 50)
print("REGEX EXTRACTION")

# Name
name_pattern = r"My friend is ([A-Z][a-zA-ZÀ-ỹ\s]+) who"
name = re.findall(name_pattern, text)

# Age
age_pattern = r"(\d{1,2}) years old"
age = re.findall(age_pattern, text)

# Email
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?=[^\w]|$)" 
email = re.findall(email_pattern, text) 

print("Name:", name)
print("Age:", age)
print("Email:", email)

