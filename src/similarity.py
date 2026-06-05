# similarity.py
# ------------------------------------------------
# Combines Naive, KMP, and Rabin-Karp results
# Calculates final plagiarism percentage
# ------------------------------------------------

from src.naive_match import calculate_naive_similarity
from src.kmp import calculate_kmp_similarity
from src.rabin_karp import calculate_rabin_similarity


def calculate_final_similarity(
        original_tokens,
        submitted_tokens):
    """
    Calculate similarity scores using
    all three algorithms.

    Parameters:
        original_tokens (list)
        submitted_tokens (list)

    Returns:
        dict
    """

    naive_score = calculate_naive_similarity(
        original_tokens,
        submitted_tokens
    )

    kmp_score = calculate_kmp_similarity(
        original_tokens,
        submitted_tokens
    )

    rabin_score = calculate_rabin_similarity(
        original_tokens,
        submitted_tokens
    )

    final_score = round(
        (naive_score + kmp_score + rabin_score) / 3,
        2
    )

    return {
        "naive": naive_score,
        "kmp": kmp_score,
        "rabin_karp": rabin_score,
        "final": final_score
    }


def get_plagiarism_level(score):
    """
    Determine plagiarism risk level.

    Parameters:
        score (float)

    Returns:
        str
    """

    if score < 30:
        return "Low Similarity"

    elif score < 60:
        return "Moderate Similarity"

    elif score < 80:
        return "High Similarity"

    else:
        return "Very High Similarity"


def is_plagiarism_detected(
        score,
        threshold=50):
    """
    Check whether plagiarism is detected.

    Parameters:
        score (float)
        threshold (float)

    Returns:
        bool
    """

    return score >= threshold


def generate_similarity_summary(scores):
    """
    Create a summary dictionary.

    Parameters:
        scores (dict)

    Returns:
        dict
    """

    final_score = scores["final"]

    return {
        "naive_score": scores["naive"],
        "kmp_score": scores["kmp"],
        "rabin_score": scores["rabin_karp"],
        "final_score": final_score,
        "level": get_plagiarism_level(final_score),
        "plagiarism_detected":
            is_plagiarism_detected(final_score)
    }