# NLP CV Analyzer

A Python-based natural language processing project for comparing a candidate CV with a job description and measuring how well their profiles align.

The application reads a CV in PDF format, extracts text, preprocesses it with NLP techniques, identifies relevant technical skills, compares them with the required skills from a job description, and computes a similarity score using TF-IDF and cosine similarity.

## Overview

This project is designed to help with a common recruitment problem:

- a CV contains unstructured text
- a job description contains a different set of unstructured text
- both must be transformed into a comparable representation
- the system should highlight matching skills and overall compatibility

The CLI-based workflow calculates:

- matched skills between the CV and job requirements
- missing skills from the candidate profile
- overall CV/job match score
- a quick textual similarity measure between both documents

## Features

- PDF CV text extraction using PyPDF
- Job description loading from a plain text file
- Text normalization and cleaning
- Tokenization, stop-word removal, and lemmatization
- Technical skill detection using a built-in skill dictionary
- Candidate vs. job skill comparison
- TF-IDF vectorization and cosine similarity scoring
- Terminal-based results view for quick analysis

## Tech Stack

- Python 3
- NLTK
- scikit-learn
- PyPDF
- Regular expressions for text cleanup

## Project Structure

```text
.
├── main.py                 # Entry point for the CLI app
├── pdf_reader.py           # PDF extraction logic
├── nlp_processor.py        # Text preprocessing and cleaning
├── skill_extractor.py      # Skill dictionary and comparison logic
├── requirements.txt        # Python dependencies
├── cv/                     # Sample CV files
├── jobs/                  # Sample job description files
├── README.md              # Project documentation
└── .vscode/               # VS Code workspace config
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/DevAbdelrhman/NLP-CV-Analyzer.git
cd NLP-CV-Analyzer
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Download the required NLTK data if prompted or if the package is missing:

```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

## Usage

Run the application:

```bash
python main.py
```

When prompted, provide:

- the path to a CV PDF file
- the path to a job description text file

Example:

```bash
Enter CV PDF path: ./cv/sample_cv.pdf
Enter Job Description TXT path: ./jobs/data_scientist_job.txt
```

The script will then print:

- processed token counts
- detected CV and job skills
- matched skills
- missing skills
- overall similarity score

## How It Works

1. The CV file is read as PDF text.
2. The job description is loaded from a plain text file.
3. Both documents are cleaned and tokenized.
4. Keywords are normalized using lemmatization.
5. A skill dictionary is used to detect technical competencies.
6. Skills are compared to identify overlaps and gaps.
7. TF-IDF vectorization converts the text into numeric vectors.
8. Cosine similarity computes the match percentage.

## Example Result

```text
CV / Job Match Score: 77.42%

Matched Skills:
  [✓] python
  [✓] sql
  [✓] machine learning

Missing Skills:
  [X] tensorflow
  [X] docker
```

## Notes

- This is a lightweight academic/portfolio NLP project focused on document matching.
- The skill extraction logic relies on a predefined dictionary and is best suited for common technical terms.
- The project is currently CLI-based and does not include a web UI or database.

## License

This project is provided for educational and demonstration purposes.
