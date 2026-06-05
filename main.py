# main.py
# ------------------------------------------------
# Plagiarism Detection System
# Uses:
# 1. Naive String Matching
# 2. KMP Algorithm
# 3. Rabin-Karp Algorithm
# ------------------------------------------------

from src.file_reader import read_document
from src.preprocessor import preprocess_document

from src.naive_match import extract_matching_phrases
from src.kmp import extract_kmp_matches
from src.rabin_karp import extract_rabin_matches

from src.similarity import (
    calculate_final_similarity,
    generate_similarity_summary
)

from src.report import generate_report


def main():
    """
    Main program execution.
    """

    print("=" * 50)
    print("      PLAGIARISM DETECTOR")
    print("=" * 50)

    original_file = "data/original.txt"
    submitted_file = "data/submitted.txt"

    # Read documents
    original_text = read_document(original_file)
    submitted_text = read_document(submitted_file)

    if not original_text:
        print("Error: original.txt is empty or missing.")
        return

    if not submitted_text:
        print("Error: submitted.txt is empty or missing.")
        return

    # Preprocess documents
    original_data = preprocess_document(original_text)
    submitted_data = preprocess_document(submitted_text)

    original_tokens = original_data["tokens"]
    submitted_tokens = submitted_data["tokens"]

    # Similarity calculation
    scores = calculate_final_similarity(
        original_tokens,
        submitted_tokens
    )

    summary = generate_similarity_summary(scores)

    # Match extraction
    matched_phrases = []

    matched_phrases.extend(
        extract_matching_phrases(
            original_data["cleaned_text"],
            submitted_data["cleaned_text"]
        )
    )

    matched_phrases.extend(
        extract_kmp_matches(
            original_data["cleaned_text"],
            submitted_tokens
        )
    )

    matched_phrases.extend(
        extract_rabin_matches(
            original_data["cleaned_text"],
            submitted_tokens
        )
    )

    # Remove duplicates
    matched_phrases = list(set(matched_phrases))

    # Generate final report
    generate_report(
        summary,
        matched_phrases
    )


if __name__ == "__main__":
    main()