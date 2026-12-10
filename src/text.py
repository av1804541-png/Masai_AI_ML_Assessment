
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

STOP_WORDS = set(stopwords.words("english"))
STEMMER = PorterStemmer()


def clean_text(text):
    """Clean ticket text by removing URLs, mentions, hashtags,
    order references, punctuation, digits and stopwords.
    Apply stemming and return cleaned text.
    """
    if not isinstance(text, str):
        return ""

    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove email addresses
    text = re.sub(r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b", " ", text)

    # Remove user mentions
    text = re.sub(r"@\w+", " ", text)

    # Remove hashtags
    text = re.sub(r"#\w+", " ", text)

    # Remove order references such as ORDER000123
    text = re.sub(r"\border[-_ ]?\d+\b", " ", text)

    # Remove punctuation and digits
    text = re.sub(r"[^a-z\s]", " ", text)

    # Tokenize, remove stopwords and stem
    tokens = text.split()
    tokens = [
        STEMMER.stem(word)
        for word in tokens
        if word not in STOP_WORDS
    ]

    return " ".join(tokens)
