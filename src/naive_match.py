# naive_match.py
# ------------------------------------------------
# Naive String Matching Algorithm
# Used to find matching phrases between
# original and submitted documents
# ------------------------------------------------


def naive_search(text, pattern):
    """
    Finds all occurrences of a pattern in text
    using the Naive String Matching Algorithm.

    Parameters:
        text (str)
        pattern (str)

    Returns:
        list : starting indices of matches
    """

    matches = []

    n = len(text)
    m = len(pattern)

    if m == 0 or n == 0 or m > n:
        return matches

    for i in range(n - m + 1):

        j = 0

        while j < m and text[i + j] == pattern[j]:
            j += 1

        if j == m:
            matches.append(i)

    return matches


def extract_matching_phrases(
        original_text,
        submitted_text,
        min_phrase_length=20):
    """
    Extract matching phrases from original text.

    Parameters:
        original_text (str)
        submitted_text (str)
        min_phrase_length (int)

    Returns:
        list
    """

    matched_phrases = []

    words = submitted_text.split()

    for word in words:

        if len(word) < 4:
            continue

        positions = naive_search(original_text, word)

        if positions:

            for pos in positions:

                phrase = original_text[
                    pos: pos + min_phrase_length
                ]

                phrase = phrase.strip()

                if (
                    phrase
                    and phrase not in matched_phrases
                ):
                    matched_phrases.append(phrase)

    return matched_phrases


def calculate_naive_similarity(
        original_tokens,
        submitted_tokens):
    """
    Calculates plagiarism percentage
    using token comparison.

    Parameters:
        original_tokens (list)
        submitted_tokens (list)

    Returns:
        float
    """

    if not submitted_tokens:
        return 0.0

    matched_count = 0

    original_set = set(original_tokens)

    for token in submitted_tokens:

        if token in original_set:
            matched_count += 1

    similarity = (
        matched_count /
        len(submitted_tokens)
    ) * 100

    return round(similarity, 2)