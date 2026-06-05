# rabin_karp.py
# ------------------------------------------------
# Rabin-Karp String Matching Algorithm
# Uses rolling hash for efficient pattern search
# ------------------------------------------------

BASE = 256
PRIME = 101


def calculate_hash(text, length):
    """
    Calculate hash value for a string.

    Parameters:
        text (str)
        length (int)

    Returns:
        int
    """

    hash_value = 0

    for i in range(length):
        hash_value = (
            BASE * hash_value +
            ord(text[i])
        ) % PRIME

    return hash_value


def rabin_karp_search(text, pattern):
    """
    Search pattern inside text using
    Rabin-Karp algorithm.

    Parameters:
        text (str)
        pattern (str)

    Returns:
        list
    """

    matches = []

    n = len(text)
    m = len(pattern)

    if m == 0 or n == 0 or m > n:
        return matches

    h = 1

    for _ in range(m - 1):
        h = (h * BASE) % PRIME

    pattern_hash = calculate_hash(pattern, m)
    text_hash = calculate_hash(text, m)

    for i in range(n - m + 1):

        if pattern_hash == text_hash:

            if text[i:i + m] == pattern:
                matches.append(i)

        if i < n - m:

            text_hash = (
                BASE *
                (text_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % PRIME

            if text_hash < 0:
                text_hash += PRIME

    return matches


def calculate_rabin_similarity(
        original_tokens,
        submitted_tokens):
    """
    Calculate plagiarism percentage
    using Rabin-Karp matching.

    Parameters:
        original_tokens (list)
        submitted_tokens (list)

    Returns:
        float
    """

    if not submitted_tokens:
        return 0.0

    original_text = " ".join(original_tokens)

    matched_count = 0

    for token in submitted_tokens:

        positions = rabin_karp_search(
            original_text,
            token
        )

        if positions:
            matched_count += 1

    similarity = (
        matched_count /
        len(submitted_tokens)
    ) * 100

    return round(similarity, 2)


def extract_rabin_matches(
        original_text,
        submitted_tokens,
        phrase_length=20):
    """
    Extract matching phrases detected
    by Rabin-Karp.

    Parameters:
        original_text (str)
        submitted_tokens (list)

    Returns:
        list
    """

    matched_phrases = []

    for token in submitted_tokens:

        if len(token) < 4:
            continue

        positions = rabin_karp_search(
            original_text,
            token
        )

        for pos in positions:

            phrase = original_text[
                pos:pos + phrase_length
            ].strip()

            if (
                phrase
                and phrase not in matched_phrases
            ):
                matched_phrases.append(phrase)

    return matched_phrases