<div align="center">
# NLP CV Analyzer
### CV Analysis and Job Matching using Natural Language Processing
A command-line NLP system that analyzes CVs, extracts technical skills, and compares candidate profiles with job requirements.
<br>
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-NLP-154F5C?style=for-the-badge)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![PyPDF](https://img.shields.io/badge/PyPDF-PDF%20Processing-000000?style=for-the-badge)
![CLI](https://img.shields.io/badge/Interface-CLI-222222?style=for-the-badge)
<br>
**Academic Natural Language Processing Project**
</div>
---
## Overview
NLP CV Analyzer is a Python-based Natural Language Processing project that compares a candidate's CV with a job description.
The system accepts:
- A CV in PDF format
- A job description in TXT format
It extracts and preprocesses the text, identifies technical skills, compares required and available skills, and calculates text similarity using TF-IDF and Cosine Similarity.
The application runs entirely through the command line.
```text
CV PDF
   +
Job Description
        |
        v
  NLP Processing
        |
        v
 Skill Extraction
        |
        v
 Skill Matching
        |
        v
 TF-IDF Similarity
        |
        v
 Candidate Match Score

⸻

Problem Statement

Recruitment involves comparing candidate CVs with job requirements.

A CV contains unstructured text, while a job description contains a different form of unstructured text.

The challenge is to transform both documents into representations that can be processed and compared by a computer.

This project applies traditional NLP techniques to address this problem.

The system identifies:

* Skills present in the CV
* Skills required by the job
* Skills shared by both documents
* Skills missing from the CV
* Textual similarity between the CV and job description
* An overall candidate match score

⸻

Project Goal

The goal is to demonstrate how NLP techniques can be combined to solve a practical document-matching problem.

The project focuses on the following concepts:

Text Extraction
      |
      v
Text Preprocessing
      |
      v
Feature Extraction
      |
      v
Skill Detection
      |
      v
Document Similarity
      |
      v
Candidate Evaluation

⸻

Features

Document Processing

* PDF CV text extraction
* TXT job description loading
* Text normalization
* Text cleaning

Natural Language Processing

* Tokenization
* Stop word removal
* Lemmatization
* Text preprocessing using NLTK

Skill Analysis

* Technical skill extraction
* Required skill detection
* Skill matching
* Missing skill detection

Similarity Analysis

* TF-IDF vectorization
* Cosine Similarity
* CV and job description similarity score

Candidate Evaluation

* Skill matching score
* Text similarity score
* Overall CV / Job Match Score
* Matched skills report
* Missing skills report

Interface

* Command Line Interface
* Interactive terminal input
* Structured terminal output

⸻

Technology Stack

Technology	Purpose
Python	Core programming language
NLTK	Natural Language Processing
Scikit-learn	TF-IDF and Cosine Similarity
PyPDF	PDF text extraction
Regular Expressions	Text cleaning and processing
CLI	User interaction

⸻

NLP Pipeline

The system follows this processing pipeline:

                         CV PDF
                            |
                            v
                  PDF Text Extraction
                            |
                            v
                   Text Preprocessing
                            |
              +-------------+-------------+
              |             |             |
              v             v             v
        Tokenization   Stop Words   Lemmatization
                         Removal
              |             |             |
              +-------------+-------------+
                            |
                            v
                       Clean Text
                            |
              +-------------+-------------+
              |                           |
              v                           v
       Skill Extraction                TF-IDF
              |                           |
              v                           v
       Skill Matching              Cosine Similarity
              |                           |
              +-------------+-------------+
                            |
                            v
                    Final Match Score
                            |
                            v
                       CLI Results

⸻

System Architecture

+---------------------+
|        USER         |
+----------+----------+
           |
           |
     +-----+------+
     |            |
     v            v
+---------+   +------------------+
| CV PDF  |   | Job Description  |
+----+----+   +--------+---------+
     |                 |
     v                 v
+---------+      +-----------+
|  PDF    |      | TXT Reader|
| Parser  |      |           |
+----+----+      +-----+-----+
     |                 |
     +--------+--------+
              |
              v
    +----------------------+
    |  NLP Preprocessing   |
    +----------+-----------+
               |
               v
    +----------------------+
    |   Cleaned Documents  |
    +----------+-----------+
               |
       +-------+-------+
       |               |
       v               v
+-------------+   +------------+
|   Skills    |   |   TF-IDF   |
| Extraction  |   | Vectorizer |
+------+------+   +------+-----+
       |                 |
       v                 v
+-------------+   +------------+
|    Skill    |   |   Cosine   |
|   Matching  |   | Similarity |
+------+------+   +------+-----+
       |                 |
       +--------+--------+
                |
                v
      +-------------------+
      |  Scoring Engine   |
      +---------+---------+
                |
                v
      +-------------------+
      |    CLI Results    |
      +-------------------+

⸻

NLP Techniques

1. PDF Text Extraction

The first step is extracting readable text from the candidate’s PDF CV.

CV.pdf
  |
  v
PDF Parser
  |
  v
Raw CV Text

The project uses PyPDF to read the PDF content.

The extracted text becomes the input for the NLP preprocessing stage.

⸻

2. Text Preprocessing

Raw documents may contain:

* Uppercase and lowercase variations
* Punctuation
* Unnecessary words
* Different forms of the same word

The preprocessing stage prepares the documents for analysis.

Raw Text
   |
   v
Normalization
   |
   v
Tokenization
   |
   v
Stop Word Removal
   |
   v
Lemmatization
   |
   v
Processed Text

⸻

3. Tokenization

Tokenization divides text into individual tokens.

Example:

Python developer working with machine learning

After tokenization:

Python
developer
working
machine
learning

The project uses NLTK for NLP token processing.

⸻

4. Stop Word Removal

Stop words are common words that usually provide limited information for document comparison.

For example:

I am a Python developer

can be reduced to:

Python developer

Removing these words reduces unnecessary information during processing.

⸻

5. Lemmatization

Lemmatization attempts to reduce words to their base form.

Example:

developers

can be reduced to:

developer

This helps reduce variations of related words before further analysis.

⸻

6. Skill Extraction

The system searches the documents for known technical skills.

Examples include:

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

The skill extraction process is applied to both:

Candidate CV
Job Description

⸻

7. Skill Matching

After extracting skills, the system compares the candidate’s skills with the required job skills.

Example:

Required Skills

Python
SQL
Machine Learning
NLP
Docker
Git
Scikit-learn

Candidate Skills

Python
SQL
Machine Learning
NLP
Git

The system produces:

Matched Skills

Python
SQL
Machine Learning
NLP
Git

Missing Skills

Docker
Scikit-learn

This provides a direct view of the candidate’s skill gap.

⸻

8. TF-IDF

TF-IDF stands for:

Term Frequency - Inverse Document Frequency

TF-IDF represents words numerically according to their importance within the documents.

The system generates vectors for:

Candidate CV
Job Description

These vectors are then compared.

TF-IDF is a lexical representation.

It focuses on the words that appear in the documents and how important those words are within the text.

It does not provide full semantic understanding.

⸻

9. Cosine Similarity

Cosine Similarity measures the similarity between the TF-IDF vectors.

Conceptually:

CV Vector
    \
     \
      >---- Similarity ----> Score
     /
    /
Job Vector

The value ranges from:

0

to:

1

where:

0 = No similarity
1 = Maximum similarity

The project converts this value into a percentage.

For example:

Cosine Similarity = 0.72
Text Similarity = 72%

⸻

Scoring System

The candidate score combines skill matching and textual similarity.

The current scoring model is:

70% Skill Matching
30% Text Similarity

The formula is:

Final Score =
(Skill Score × 0.70)
+
(Text Similarity × 0.30)

For example:

Skill Score       = 71.4%
Text Similarity   = 18.2%
Final Score =
(71.4 × 0.70) +
(18.2 × 0.30)
= 55.44%

The skill score focuses on technical requirements.

The text similarity score measures lexical similarity between the processed documents.

⸻

Example Input

CV

Python Developer
Skills:
Python
SQL
Git
GitHub
MySQL

Job Description

We are looking for a Python Developer.
Requirements:
Python
SQL
Machine Learning
NLP
Docker
Git
Scikit-learn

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
    CV skills found: 4
    Required skills: 7
[5] Calculating TF-IDF similarity...
============================================================
                    RESULTS
============================================================
CV / Job Match Score: 7.16%
Matched Skills:
  [✓] git
  [✓] sql
Missing Skills:
  [X] docker
  [X] machine learning
  [X] nlp
  [X] python
  [X] scikit-learn
All CV Skills:
  git, github, mysql, sql
Required Skills:
  docker, git, machine learning, nlp, python, scikit-learn, sql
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

Source Files

File	Description
main.py	Main CLI application and program flow
nlp_processor.py	Text preprocessing and NLTK operations
pdf_reader.py	Extracts text from CV PDF files
skill_extractor.py	Detects and compares technical skills
requirements.txt	Python package dependencies
cv/	Stores CV PDF files
jobs/	Stores job description TXT files
README.md	Project documentation

⸻

Installation

Requirements

Make sure Python 3 is installed.

Check the installed version:

python3 --version

Example:

Python 3.14.x

⸻

Create a Virtual Environment

Create the environment:

python3 -m venv .venv

Activate it:

source .venv/bin/activate

After activation, your terminal should show:

(.venv)

⸻

Install Dependencies

Install all project dependencies:

python3 -m pip install -r requirements.txt

You can verify NLTK:

python3 -c "import nltk; print('NLTK OK')"

You can also verify Scikit-learn:

python3 -c "import sklearn; print('Scikit-learn OK')"

⸻

Run the Application

Make sure the virtual environment is active:

source .venv/bin/activate

Run:

python3 main.py

The application will ask for the CV path:

Enter CV PDF path:

Example:

cv/CV.pdf

Then enter the job description path:

Enter Job Description TXT path:

Example:

jobs/job.txt

⸻

Job Description Format

The job description should be a plain text file.

Example:

Python Developer
We are looking for a Python Developer
with experience in:
Python
SQL
Machine Learning
NLP
Docker
Git
Scikit-learn
Experience with software development
and machine learning is preferred.

Save it as:

jobs/job.txt

⸻

Complete Workflow

1. Start Application
        |
        v
2. Enter CV PDF Path
        |
        v
3. Extract CV Text
        |
        v
4. Enter Job Description Path
        |
        v
5. Load Job Description
        |
        v
6. Preprocess Both Documents
        |
        v
7. Extract Skills
        |
        v
8. Compare Skills
        |
        v
9. Generate TF-IDF Vectors
        |
        v
10. Calculate Cosine Similarity
        |
        v
11. Calculate Match Score
        |
        v
12. Display Results

⸻

Academic Concepts Demonstrated

This project demonstrates the practical use of several NLP concepts.

Concept	Application
Text Extraction	Reading CV content
Tokenization	Splitting documents into tokens
Stop Word Removal	Reducing common words
Lemmatization	Normalizing word forms
Feature Extraction	Converting text into numerical features
TF-IDF	Representing word importance
Cosine Similarity	Measuring document similarity
Information Extraction	Detecting technical skills
Text Matching	Comparing CV and job requirements

⸻

Limitations

Predefined Skill Dictionary

The current system depends on a predefined list of technical skills.

If a skill is not included in the dictionary, the system may not detect it.

⸻

Lexical Similarity

The current similarity model uses TF-IDF and Cosine Similarity.

This means that the system mainly evaluates word-level similarity.

For example:

Machine Learning Engineer

and:

AI model development

may have related meanings but limited lexical overlap.

The current system does not fully understand that semantic relationship.

⸻

PDF Text Extraction

The system works with text that can be extracted from the PDF.

Image-only or scanned PDFs may require OCR before their text can be processed.

⸻

Future Improvements

NLP Improvements

* Named Entity Recognition
* Better skill normalization
* Skill synonyms
* Multi-word entity recognition
* Improved text preprocessing
* Semantic similarity

⸻

Transformer-Based Similarity

A future version can replace or complement TF-IDF with transformer-based embeddings.

Potential technologies include:

BERT
Sentence-BERT
Sentence Transformers

The future architecture could become:

CV
 |
 v
Transformer Embedding
 |
 v
Semantic Vector
 |
 +----------------+
                  |
Job               |
 |                |
 v                |
Transformer       |
Embedding         |
 |                |
 v                |
Semantic Vector --+
        |
        v
Semantic Similarity

This would allow the system to capture relationships between words and phrases beyond exact lexical overlap.

⸻

Arabic NLP Support

A future version can support Arabic CVs and job descriptions.

Possible improvements include:

* Arabic tokenization
* Arabic stop word removal
* Arabic normalization
* Arabic stemming
* Arabic lemmatization
* Arabic Named Entity Recognition
* Arabic skill extraction

A multilingual version could support:

English
Arabic

and eventually other languages.

⸻

Future System Architecture

The current project uses traditional NLP techniques.

A future version could evolve into:

                 CV
                  |
                  v
          Document Extraction
                  |
                  v
          Multilingual NLP
                  |
          +-------+-------+
          |               |
          v               v
    Skill Extraction   Embeddings
          |               |
          v               v
    Skill Matching   Semantic Search
          |               |
          +-------+-------+
                  |
                  v
           Candidate Ranking
                  |
                  v
             Final Score

⸻

Security and Privacy

CV documents may contain personal information.

For development and testing:

* Avoid committing personal CVs to public repositories.
* Keep private documents outside the repository.
* Use sample CVs when publishing the project.
* Add sensitive files to .gitignore.

Example:

.venv/
__pycache__/
*.pyc
cv/*.pdf

⸻

Development Notes

The project is designed around separate modules.

main.py
    |
    +---- pdf_reader.py
    |
    +---- nlp_processor.py
    |
    +---- skill_extractor.py

This separation keeps document extraction, NLP processing, and skill analysis independent.

It also makes future improvements easier to implement.

⸻

Example Development Workflow

# Create environment
python3 -m venv .venv
# Activate environment
source .venv/bin/activate
# Install dependencies
python3 -m pip install -r requirements.txt
# Run application
python3 main.py

⸻

Project Objectives

The project aims to demonstrate:

                 NLP
                  |
       +----------+----------+
       |          |          |
       v          v          v
    Text       Feature    Information
 Processing   Extraction  Extraction
       |          |          |
       +----------+----------+
                  |
                  v
             Similarity
                  |
                  v
             Evaluation

The result is a complete NLP pipeline applied to a practical document-matching problem.

⸻

Future Roadmap

Version 1

* PDF CV extraction
* Job description loading
* NLTK preprocessing
* Skill extraction
* Skill matching
* TF-IDF
* Cosine Similarity
* CLI output

Version 2

* Improved skill dictionary
* Skill synonyms
* Better entity extraction
* Multiple CV comparison
* Candidate ranking

Version 3

* Transformer embeddings
* Semantic similarity
* BERT / Sentence Transformers
* Advanced candidate ranking

Version 4

* Arabic NLP
* Multilingual CV analysis
* Arabic skill extraction
* Multilingual semantic matching

⸻

License

This project was developed for educational and academic purposes.

You may modify and extend the project for learning and research purposes.

⸻

Author

<div align="center">

NLP CV Analyzer

Academic Natural Language Processing Project

Built with:

Python · NLTK · Scikit-learn · PyPDF

</div>
```
