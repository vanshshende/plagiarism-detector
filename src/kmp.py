# kmp.py
# ------------------------------------------------
# Knuth-Morris-Pratt (KMP) String Matching Algorithm
# Used for efficient pattern searching
# ------------------------------------------------


def build_lps(pattern):
    """
    Build Longest Prefix Suffix (LPS) array.

    Parameters:
        pattern (str)

    Returns:
        list
    """

    m = len(pattern)

    lps = [0] * m

    length = 0
    i = 1

    while i < m:

        if pattern[i] == pattern[length]:

            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    """
    Search pattern in text using KMP.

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

    lps = build_lps(pattern)

    i = 0  # text index
    j = 0  # pattern index

    while i < n:

        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:

            matches.append(i - j)

            j = lps[j - 1]

        elif i < n and text[i] != pattern[j]:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches


def calculate_kmp_similarity(
        original_tokens,
        submitted_tokens):
    """
    Calculate similarity percentage
    using KMP-based token matching.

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

        result = kmp_search(
            original_text,
            token
        )

        if result:
            matched_count += 1

    similarity = (
        matched_count /
        len(submitted_tokens)
    ) * 100

    return round(similarity, 2)


def extract_kmp_matches(
        original_text,
        submitted_tokens,
        min_length=20):
    """
    Extract matching phrases found using KMP.

    Parameters:
        original_text (str)
        submitted_tokens (list)

    Returns:
        list
    """

    matches_found = []

    for token in submitted_tokens:

        if len(token) < 4:
            continue

        positions = kmp_search(
            original_text,
            token
        )

        for pos in positions:

            phrase = original_text[
                pos:pos + min_length
            ].strip()

            if (
                phrase
                and phrase not in matches_found
            ):
                matches_found.append(phrase)

    return matches_found