import re
from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize
from nltk.stem import WordNetLemmatizer


try:
    STOP_WORDS = set(stopwords.words("english"))
except LookupError:
    STOP_WORDS = {
        "a", "an", "the",
        "and", "or", "but",
        "if", "in", "on", "at",
        "to", "for", "of",
        "with", "from",
        "is", "are", "was", "were",
        "be", "been", "being",
        "this", "that",
        "it", "as", "by",
        "about", "into", "through",
        "during", "before", "after",
        "above", "below",
        "up", "down", "out", "off",
        "over", "under",
        "again", "further", "then", "once",
        "i", "you", "he", "she",
        "we", "they",
        "my", "your", "his",
        "her", "our", "their"
    }


lemmatizer = WordNetLemmatizer()


def preprocess_text(text):

    text = text.lower()

    text = re.sub(
        r"https?://\S+|www\.\S+",
        " ",
        text
    )

    text = re.sub(
        r"[^a-zA-Z\s]",
        " ",
        text
    )

    # NLTK tokenizer that does not require punkt_tab
    tokens = wordpunct_tokenize(text)

    tokens = [
        token
        for token in tokens
        if token not in STOP_WORDS
        and len(token) > 1
    ]

    try:
        tokens = [
            lemmatizer.lemmatize(token)
            for token in tokens
        ]
    except LookupError:
        pass

    return tokens


def clean_text(text):

    return " ".join(
        preprocess_text(text)
    )
