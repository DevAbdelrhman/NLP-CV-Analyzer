تمام. بما إنك لغيت الـ UI وخليت المشروع CLI فقط، يبقى الـ README لازم يعكس المشروع الحقيقي ومايبقاش فيه أي Streamlit أو Dashboard أو Screenshots وهمية.

ده README أنسب للمشروع الحالي، ومظهره هيبقى كويس جدًا على GitHub.

<div align="center">
# NLP CV Analyzer
### CV Analysis & Job Matching using Natural Language Processing
A command-line NLP system that analyzes a candidate's CV, extracts technical skills, and compares them with a job description.
<br>
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-NLP-154F5C?style=for-the-badge)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![PyPDF](https://img.shields.io/badge/PyPDF-PDF%20Processing-000000?style=for-the-badge)
<br>
NLP Course Project
</div>
---
# Overview
NLP CV Analyzer is a Python-based Natural Language Processing project designed to compare a candidate's CV with a job description.
The system reads a CV from a PDF file and a job description from a TXT file.
It then performs NLP preprocessing, extracts technical skills, calculates text similarity using TF-IDF and Cosine Similarity, and reports matched and missing skills.
The entire application runs through the Command Line Interface.
---
# Project Goal
The goal of this project is to demonstrate how Natural Language Processing can be applied to a real-world recruitment problem.
Instead of manually comparing a CV with a job description, the system performs the following process:
```text
CV PDF
   |
   v
Text Extraction
   |
   v
NLP Preprocessing
   |
   v
Skill Extraction
   |
   v
Skill Matching
   |
   v
TF-IDF
   |
   v
Cosine Similarity
   |
   v
Candidate Match Score

⸻

Features

* PDF CV text extraction
* Job description processing
* Text cleaning
* Tokenization
* Stop word removal
* Lemmatization
* Technical skill extraction
* Required skill extraction
* Matched skill detection
* Missing skill detection
* TF-IDF vectorization
* Cosine similarity
* Candidate match score
* CLI interface
* No external UI required

⸻

NLP Pipeline

The project uses several Natural Language Processing techniques.

              Raw CV
                 |
                 v
        PDF Text Extraction
                 |
                 v
         Text Preprocessing
                 |
        +--------+--------+
        |        |        |
        v        v        v
   Tokenization Stopword Lemmatization
              Removal
        |        |        |
        +--------+--------+
                 |
                 v
             Clean Text
                 |
        +--------+--------+
        |                 |
        v                 v
 Skill Extraction       TF-IDF
        |                 |
        v                 v
 Skill Matching    Cosine Similarity
        |                 |
        +--------+--------+
                 |
                 v
            Final Result

⸻

NLP Techniques

Tokenization

Tokenization splits the document into individual words or tokens.

Example:

Python developer working with machine learning

becomes:

Python
developer
working
machine
learning

The project uses NLTK for text tokenization.

⸻

Stop Word Removal

Common words that provide limited information are removed.

Example:

I am a Python developer

becomes:

Python developer

This reduces unnecessary words before similarity analysis.

⸻

Lemmatization

Lemmatization attempts to reduce words to their base form.

Example:

developers

can become:

developer

This helps reduce different forms of the same word.

⸻

Skill Extraction

The project uses a predefined technical skill dictionary.

The current system can detect skills such as:

Python
SQL
MySQL
PostgreSQL
Machine Learning
Deep Learning
NLP
Scikit-learn
Docker
Git
GitHub
Java
JavaScript
TypeScript
C++
C#
HTML
CSS
React
Node.js
Django
Flask
TensorFlow
PyTorch
Pandas
NumPy
Linux
AWS
Azure
Data Science
Data Analysis

The system searches both the CV and job description for supported skills.

⸻

Skill Matching

The system compares the skills found in the CV with the skills required by the job.

Example:

Required Skills

Python
SQL
Machine Learning
NLP
Docker
Git
Scikit-learn

CV Skills

Python
SQL
Machine Learning
NLP
Git

Matched Skills

Python
SQL
Machine Learning
NLP
Git

Missing Skills

Docker
Scikit-learn

This allows the system to identify the candidate’s skill gaps.

⸻

TF-IDF

TF-IDF stands for:

Term Frequency - Inverse Document Frequency

It converts text into numerical vectors based on word importance.

The system creates vectors for:

Candidate CV
Job Description

These vectors are then used to calculate textual similarity.

⸻

Cosine Similarity

Cosine Similarity measures the similarity between the CV and the job description.

The similarity value ranges from:

0

to:

1

The project converts this value into a percentage.

Example:

Cosine Similarity = 0.72
Text Similarity = 72%

A higher value means that the two documents share more similar terms.

⸻

Scoring

The system evaluates the candidate using two main measurements.

Skill Matching
+
Text Similarity

The current scoring model uses:

70% Skill Matching
30% Text Similarity

Formula:

Final Score =
(Skill Score × 0.70)
+
(Text Similarity × 0.30)

Example:

Skill Score       = 71.4%
Text Similarity   = 18.2%
Final Score =
(71.4 × 0.70) +
(18.2 × 0.30)
= 55.44%

⸻

Candidate Classification

The final score can be interpreted using the following ranges:

80% - 100%
Strong Candidate Match
60% - 79%
Good Candidate Match
40% - 59%
Moderate Candidate Match
0% - 39%
Low Candidate Match

⸻

Example Output

============================================================
              NLP CV ANALYZER
============================================================
Enter CV PDF path: cv/CV.pdf
Enter Job Description TXT path: jobs/job.txt
============================================================
              NLP CV ANALYZER
============================================================
[1] Reading CV...
    CV loaded successfully.
[2] Reading Job Description...
    Job description loaded.
[3] Running NLTK preprocessing...
    CV tokens: 195
    Job tokens: 22
[4] Extracting skills...
    CV skills found: 6
    Required skills: 7
[5] Calculating TF-IDF similarity...
============================================================
                    RESULTS
============================================================
CV / Job Match Score: 55.44%
Matched Skills:
  [✓] git
  [✓] machine learning
  [✓] nlp
  [✓] python
  [✓] sql
Missing Skills:
  [X] docker
  [X] scikit-learn
All CV Skills:
  git, machine learning, nlp, python, sql
Required Skills:
  docker, git, machine learning, nlp,
  python, scikit-learn, sql
============================================================

⸻

Project Structure

Project NLP/
│
├── main.py
├── nlp_processor.py
├── pdf_reader.py
├── skill_extractor.py
├── requirements.txt
├── README.md
│
├── cv/
│   └── CV.pdf
│
└── jobs/
    └── job.txt

⸻

File Description

File	Description
main.py	Main CLI application
nlp_processor.py	NLP preprocessing
pdf_reader.py	Extracts text from PDF files
skill_extractor.py	Detects and compares technical skills
requirements.txt	Python dependencies
cv/	Candidate CV files
jobs/	Job descriptions
README.md	Project documentation

⸻

Installation

1. Clone the Repository

git clone <YOUR_REPOSITORY_URL>

Move into the project:

cd "Project NLP"

⸻

2. Create Virtual Environment

python3 -m venv .venv

Activate it:

source .venv/bin/activate

⸻

3. Install Dependencies

python3 -m pip install -r requirements.txt

⸻

Requirements

The project uses:

nltk
scikit-learn
pypdf

You can install them manually with:

python3 -m pip install nltk scikit-learn pypdf

⸻

Running the Project

Make sure the virtual environment is activated.

source .venv/bin/activate

Run the application:

python3 main.py

The program will ask for the CV path:

Enter CV PDF path:

Example:

cv/CV.pdf

Then enter the job description:

Enter Job Description TXT path:

Example:

jobs/job.txt

⸻

Input Format

CV

The CV must be provided as a PDF file.

Example:

cv/CV.pdf

⸻

Job Description

The job description should be stored as a TXT file.

Example:

jobs/job.txt

Example content:

We are looking for a Python Developer.
Requirements:
Python
SQL
Machine Learning
NLP
Docker
Git
Scikit-learn
Experience with software development
and machine learning is preferred.

⸻

System Workflow

User
 |
 +---- CV PDF
 |
 +---- Job Description
 |
 v
PDF/Text Extraction
 |
 v
NLP Preprocessing
 |
 +---- Tokenization
 |
 +---- Stop Word Removal
 |
 +---- Lemmatization
 |
 v
Skill Extraction
 |
 v
Skill Matching
 |
 v
TF-IDF Vectorization
 |
 v
Cosine Similarity
 |
 v
Candidate Score
 |
 v
CLI Results

⸻

Academic Concepts

This project demonstrates several concepts from Natural Language Processing.

Text Preprocessing

Cleaning raw text before analysis.

Tokenization

Splitting text into tokens.

Stop Word Removal

Removing common words that contribute limited information.

Lemmatization

Reducing words to their base form.

Feature Extraction

Representing text numerically using TF-IDF.

Similarity Measurement

Using Cosine Similarity to compare documents.

Information Extraction

Extracting technical skills from unstructured CV text.

Text Matching

Comparing candidate information with job requirements.

⸻

Limitations

The current system uses a predefined skill dictionary.

A technology that is not included in the dictionary may not be detected.

The current similarity model also uses TF-IDF.

TF-IDF focuses on word overlap and does not fully understand semantic meaning.

For example:

Machine Learning Engineer

and:

AI model development

may have related meanings but limited word overlap.

A future version can use transformer-based embeddings to improve semantic understanding.

⸻

Future Development

NLP

* Arabic NLP support
* Named Entity Recognition
* BERT embeddings
* Sentence Transformers
* Semantic similarity
* Better skill normalization

CV Analysis

* Candidate name extraction
* Email extraction
* Phone number extraction
* University extraction
* Degree extraction
* Education extraction
* Work experience extraction
* Certification extraction

Recruitment

* Multiple CV analysis
* Candidate ranking
* Job recommendation
* Skill gap analysis
* Resume improvement suggestions
* Candidate database

⸻

Why NLP?

A CV is unstructured text.

A job description is also unstructured text.

The main challenge is transforming both documents into a structured representation that can be compared computationally.

The project solves this through:

Unstructured Text
       ↓
NLP Processing
       ↓
Structured Features
       ↓
Skill Information
       ↓
Numerical Representation
       ↓
Similarity
       ↓
Candidate Evaluation

⸻

Educational Purpose

This project was developed for an NLP course.

It demonstrates how multiple Natural Language Processing techniques can work together in a practical application.

The project combines:

NLTK
+
Text Preprocessing
+
Skill Extraction
+
TF-IDF
+
Cosine Similarity
+
Python

into a single CV analysis system.

⸻

Future Vision

The current project focuses on traditional NLP techniques.

A future version can evolve into a semantic CV intelligence system using:

BERT
   +
Sentence Transformers
   +
Named Entity Recognition
   +
Semantic Search
   +
Skill Ontologies
   +
Candidate Ranking

This would allow the system to understand relationships between skills and experience rather than relying only on exact word matches.

⸻

License

This project is developed for educational and academic purposes.

⸻

<div align="center">

NLP CV Analyzer

Built with Python, NLTK, Scikit-learn, and PyPDF.

NLP Course Project

</div>
