# report.py
# ------------------------------------------------
# Report Generation Module
# Displays and saves plagiarism results
# ------------------------------------------------

import os


def print_report(summary, matched_phrases):
    """
    Display plagiarism report on screen.

    Parameters:
        summary (dict)
        matched_phrases (list)
    """

    print("\n" + "=" * 50)
    print("      PLAGIARISM DETECTION REPORT")
    print("=" * 50)

    print(f"\nNaive Similarity      : {summary['naive_score']}%")
    print(f"KMP Similarity        : {summary['kmp_score']}%")
    print(f"Rabin-Karp Similarity : {summary['rabin_score']}%")

    print(f"\nFinal Similarity      : {summary['final_score']}%")
    print(f"Similarity Level      : {summary['level']}")

    if summary["plagiarism_detected"]:
        print("\nStatus : Potential Plagiarism Detected")
    else:
        print("\nStatus : No Significant Plagiarism")

    print("\nMatched Phrases:")

    if matched_phrases:

        for i, phrase in enumerate(matched_phrases, start=1):
            print(f"{i}. {phrase}")

    else:
        print("No matching phrases found.")

    print("\n" + "=" * 50)


def save_report(
        summary,
        matched_phrases,
        output_file="outputs/report.txt"):
    """
    Save plagiarism report to a file.

    Parameters:
        summary (dict)
        matched_phrases (list)
        output_file (str)
    """

    output_folder = os.path.dirname(output_file)

    if output_folder:
        os.makedirs(output_folder, exist_ok=True)

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("=" * 50 + "\n")
        file.write("PLAGIARISM DETECTION REPORT\n")
        file.write("=" * 50 + "\n\n")

        file.write(
            f"Naive Similarity      : "
            f"{summary['naive_score']}%\n"
        )

        file.write(
            f"KMP Similarity        : "
            f"{summary['kmp_score']}%\n"
        )

        file.write(
            f"Rabin-Karp Similarity : "
            f"{summary['rabin_score']}%\n"
        )

        file.write(
            f"\nFinal Similarity      : "
            f"{summary['final_score']}%\n"
        )

        file.write(
            f"Similarity Level      : "
            f"{summary['level']}\n"
        )

        status = (
            "Potential Plagiarism Detected"
            if summary["plagiarism_detected"]
            else "No Significant Plagiarism"
        )

        file.write(f"Status                : {status}\n")

        file.write("\nMatched Phrases:\n")

        if matched_phrases:

            for i, phrase in enumerate(
                    matched_phrases,
                    start=1):

                file.write(
                    f"{i}. {phrase}\n"
                )

        else:
            file.write(
                "No matching phrases found.\n"
            )


def generate_report(
        summary,
        matched_phrases):
    """
    Generate complete report.

    Parameters:
        summary (dict)
        matched_phrases (list)
    """

    print_report(
        summary,
        matched_phrases
    )

    save_report(
        summary,
        matched_phrases
    )

    print(
        "\nReport saved successfully "
        "to outputs/report.txt"
    )