import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from pdf_reader import extract_text_from_pdf
from nlp_processor import clean_text, preprocess_text
from skill_extractor import (
    extract_skills,
    compare_skills
)


def calculate_similarity(cv_text, job_text):

    cv_clean = clean_text(cv_text)
    job_clean = clean_text(job_text)

    documents = [
        cv_clean,
        job_clean
    ]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        documents
    )

    similarity = cosine_similarity(
        vectors[0],  # type: ignore
        vectors[1]  # type: ignore
    )[0][0]

    return similarity * 100


def read_job_description(path):

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


def print_header():

    print()
    print("=" * 60)
    print("              NLP CV ANALYZER")
    print("=" * 60)
    print()


def analyze(cv_path, job_path):

    print_header()

    print("[1] Reading CV...")

    cv_text = extract_text_from_pdf(
        cv_path
    )

    if not cv_text.strip():

        print("Error: Could not extract CV text.")
        return

    print("    CV loaded successfully.")

    print()
    print("[2] Reading Job Description...")

    job_text = read_job_description(
        job_path
    )

    print("    Job description loaded.")

    print()
    print("[3] Running NLTK preprocessing...")

    cv_tokens = preprocess_text(
        cv_text
    )

    job_tokens = preprocess_text(
        job_text
    )

    print(
        f"    CV tokens: {len(cv_tokens)}"
    )

    print(
        f"    Job tokens: {len(job_tokens)}"
    )

    print()
    print("[4] Extracting skills...")

    cv_skills = extract_skills(
        cv_text
    )

    job_skills = extract_skills(
        job_text
    )

    matched, missing = compare_skills(
        cv_skills,
        job_skills
    )

    print(
        f"    CV skills found: {len(cv_skills)}"
    )

    print(
        f"    Required skills: {len(job_skills)}"
    )

    print()
    print("[5] Calculating TF-IDF similarity...")

    score = calculate_similarity(
        cv_text,
        job_text
    )

    print()
    print("=" * 60)
    print("                    RESULTS")
    print("=" * 60)

    print()

    print(
        f"CV / Job Match Score: {score:.2f}%"
    )

    print()

    print("Matched Skills:")

    if matched:

        for skill in matched:
            print(
                f"  [✓] {skill}"
            )

    else:

        print("  No matching skills.")

    print()

    print("Missing Skills:")

    if missing:

        for skill in missing:
            print(
                f"  [X] {skill}"
            )

    else:

        print(
            "  No missing skills."
        )

    print()

    print("All CV Skills:")

    if cv_skills:

        print(
            "  " + ", ".join(cv_skills)
        )

    else:

        print(
            "  No skills detected."
        )

    print()

    print("Required Skills:")

    if job_skills:

        print(
            "  " + ", ".join(job_skills)
        )

    else:

        print(
            "  No skills detected."
        )

    print()

    print("=" * 60)


def main():

    print_header()

    cv_path = input(
        "Enter CV PDF path: "
    ).strip()

    job_path = input(
        "Enter Job Description TXT path: "
    ).strip()

    if not os.path.exists(cv_path):

        print(
            f"\nError: CV file not found: {cv_path}"
        )

        return

    if not os.path.exists(job_path):

        print(
            f"\nError: Job file not found: {job_path}"
        )

        return

    analyze(
        cv_path,
        job_path
    )


if __name__ == "__main__":
    main()