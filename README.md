# NLP CV Analyzer

An NLP-based CV analysis and job matching system built with Python, NLTK, and Scikit-learn.

The system analyzes a candidate's CV, extracts relevant skills, processes the text using NLP techniques, and compares the CV with a job description.

---

## Project Preview

**Main Interface**

**Analysis Result**

> Add your screenshots inside the `assets` folder using the names `dashboard.png` and `result.png`.

---

## Features

- PDF CV text extraction
- Natural Language Processing
- Tokenization
- Stop Word Removal
- Lemmatization
- Skill Extraction
- Skill Matching
- Missing Skill Detection
- TF-IDF Vectorization
- Cosine Similarity
- CV and Job Similarity Score
- Overall Candidate Match Score
- Command Line Interface
- Streamlit Web Interface

---

## NLP Pipeline

```
                  CV PDF
                    |
                    v
            PDF Text Extraction
                    |
                    v
            Text Preprocessing
                    |
          +---------+---------+
          |         |         |
          v         v         v
     Tokenization  Stopword  Lemmatization
          |         Removal       |
          +---------+-------------+
                    |
                    v
              Clean Text
                    |
          +---------+---------+
          |                   |
          v                   v
    Skill Extraction       TF-IDF
          |                   |
          |                   v
          |            Cosine Similarity
          |                   |
          +---------+---------+
                    |
                    v
             Final Analysis
                    |
                    v
             Match Score
```

---

## How It Works

The system receives two inputs.

**1. Candidate CV**

A PDF file containing the candidate's CV.

**2. Job Description**

A text file or text input containing the requirements of the target position.

The system then processes both documents and calculates how closely the candidate matches the job.

---

## NLP Techniques

### Tokenization

The system splits the text into individual tokens.

Example:

```
Python developer working with machine learning
```

becomes:

```
Python
developer
working
machine
learning
```

### Stop Word Removal

Common words that provide limited information are removed.

Example:

```
I am a Python developer
```

becomes:

```
Python developer
```

### Lemmatization

Lemmatization reduces words to their base form.

Example:

```
developers
```

can become:

```
developer
```

### TF-IDF

TF-IDF converts the processed text into numerical vectors based on word importance.

The system generates vectors for both:

- Candidate CV
- Job Description

### Cosine Similarity

Cosine similarity measures the similarity between the CV and the job description.

The result is converted into a percentage.

---

## Skill Matching

The system extracts technical skills from both documents.

**Job Requirements**

```
Python
SQL
Machine Learning
NLP
Docker
Git
Scikit-learn
```

**Candidate Skills**

```
Python
SQL
Machine Learning
NLP
Git
```

**Result**

Matched Skills:
- Python
- SQL
- Machine Learning
- NLP
- Git

Missing Skills:
- Docker
- Scikit-learn

---

## Scoring System

The final score combines two measurements.

| Component        | Weight |
|-------------------|--------|
| Skill Matching     | 70%    |
| Text Similarity    | 30%    |

The calculation is:

```
Final Score =
(Skill Score × 0.70)
+
(Text Similarity × 0.30)
```

Example:

```
Skill Score       = 71.4%
Text Similarity   = 18.2%

Final Score =
(71.4 × 0.70) +
(18.2 × 0.30)
= 55.44%
```

---

## Technology Stack

| Technology            | Purpose                            |
|------------------------|-------------------------------------|
| Python                 | Core programming language           |
| NLTK                   | Natural Language Processing         |
| Scikit-learn            | TF-IDF and Cosine Similarity        |
| PyPDF                  | PDF text extraction                 |
| Streamlit               | Web Interface                       |
| Regular Expressions     | Text cleaning                       |

---

## Project Structure

```
Project NLP/
│
├── app.py
├── main.py
├── nlp_processor.py
├── pdf_reader.py
├── skill_extractor.py
├── requirements.txt
├── README.md
│
├── assets/
│   ├── dashboard.png
│   └── result.png
│
├── cv/
│   └── CV.pdf
│
└── jobs/
    └── job.txt
```

---

## Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
```

Move into the project directory:

```bash
cd "Project NLP"
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

---

## CLI Usage

Run the command line version:

```bash
python3 main.py
```

Enter the CV path:

```
cv/CV.pdf
```

Enter the job description:

```
jobs/job.txt
```

The system will display the analysis in the terminal.

---

## Web Interface

Run the Streamlit interface:

```bash
python3 -m streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

The interface allows the user to:

- Upload a CV
- Enter a job description
- Analyze the CV
- View the match score
- View matched skills
- View missing skills
- View NLP statistics
- View processed text

---

## Example Output

```
============================================================
                    RESULTS
============================================================
CV / Job Match Score: 71.42%

Matched Skills:
  [✓] git
  [✓] machine learning
  [✓] nlp
  [✓] python
  [✓] sql

Missing Skills:
  [X] docker
  [X] scikit-learn
============================================================
```

---

## Current Skill Database

The current version supports skills such as:

Python, Java, C++, C#, JavaScript, TypeScript, HTML, CSS, React, Node.js, Django, Flask, SQL, MySQL, PostgreSQL, MongoDB, Machine Learning, Deep Learning, Artificial Intelligence, NLP, TensorFlow, PyTorch, Scikit-learn, Docker, Kubernetes, Git, GitHub, Linux, AWS, Azure, Data Analysis, Data Science, Pandas, NumPy

---

## Future Improvements

### Natural Language Processing

- Arabic NLP support
- Arabic tokenization
- Arabic stop words
- Arabic lemmatization
- Named Entity Recognition
- Semantic similarity using BERT
- Sentence Transformers

### CV Information Extraction

- Candidate name
- Email
- Phone number
- University
- Degree
- Graduation year
- Work experience
- Education
- Certifications
- Technical skills

### Recruitment Features

- Multiple CV ranking
- Job recommendation
- Candidate ranking
- Resume improvement suggestions
- Skill gap analysis
- Automatic job category detection

---

## System Architecture

```
                    +----------------+
                    |   User Input   |
                    +-------+--------+
                            |
                +-----------+-----------+
                |                       |
                v                       v
          Candidate CV            Job Description
                |                       |
                v                       v
        PDF Text Extraction       Text Processing
                |                       |
                +-----------+-----------+
                            |
                            v
                    NLTK Processing
                            |
                            v
                   Cleaned Documents
                            |
                +-----------+-----------+
                |                       |
                v                       v
        Skill Extraction          TF-IDF
                |                       |
                v                       v
        Skill Matching          Cosine Similarity
                |                       |
                +-----------+-----------+
                            |
                            v
                      Final Score
                            |
                            v
                     User Interface
```

---

## Academic Concepts Demonstrated

This project demonstrates several Natural Language Processing concepts.

- Text preprocessing
- Tokenization
- Stop word removal
- Lemmatization
- Feature extraction
- TF-IDF
- Vector representation
- Cosine similarity
- Information extraction
- Text classification concepts
- Similarity measurement

---

## Project Goal

The goal of this project is to demonstrate how Natural Language Processing can be applied to a real-world recruitment problem.

Instead of manually comparing a CV with a job description, the system processes both documents and identifies the skills and textual similarities that affect the candidate's match score.

---

## Author

NLP Course Project

Built with:

- Python
- NLTK
- Scikit-learn
- PyPDF
- Streamlit

---

## License

This project is developed for educational and academic purposes.
