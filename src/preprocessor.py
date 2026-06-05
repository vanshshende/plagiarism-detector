# preprocessor.py
# ------------------------------------------------
# Text cleaning, sentence splitting, tokenization
# ------------------------------------------------

import re


def clean_text(text):
    """
    Convert text to lowercase and remove
    special characters and extra spaces.

    Parameters:
        text (str)

    Returns:
        str
    """

    # Convert to lowercase
    text = text.lower()

    # Remove special characters
    text = re.sub(r"[^a-z0-9\s.?!]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def split_sentences(text):
    """
    Split text into sentences.

    Parameters:
        text (str)

    Returns:
        list
    """

    sentences = re.split(r"[.!?]+", text)

    # Remove empty sentences
    sentences = [sentence.strip()
                 for sentence in sentences
                 if sentence.strip()]

    return sentences


def tokenize(text):
    """
    Convert text into individual words.

    Parameters:
        text (str)

    Returns:
        list
    """

    return text.split()


def preprocess_document(text):
    """
    Complete preprocessing pipeline.

    Parameters:
        text (str)

    Returns:
        dict
    """

    cleaned_text = clean_text(text)

    sentences = split_sentences(cleaned_text)

    tokens = tokenize(cleaned_text)

    return {
        "cleaned_text": cleaned_text,
        "sentences": sentences,
        "tokens": tokens
    }