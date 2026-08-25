SKILLS = {
    "python": [
        "python",
        "python3"
    ],

    "sql": [
        "sql",
        "mysql",
        "postgresql",
        "postgres"
    ],

    "machine learning": [
        "machine learning",
        "machine-learning",
        "ml"
    ],

    "deep learning": [
        "deep learning",
        "deep-learning"
    ],

    "nlp": [
        "nlp",
        "natural language processing"
    ],

    "scikit-learn": [
        "scikit-learn",
        "sklearn",
        "scikit learn"
    ],

    "docker": [
        "docker",
        "docker-compose",
        "docker compose"
    ],

    "git": [
        "git",
        "github",
        "gitlab"
    ],

    "java": [
        "java"
    ],

    "javascript": [
        "javascript",
        "js"
    ],

    "typescript": [
        "typescript",
        "ts"
    ],

    "c++": [
        "c++"
    ],

    "c#": [
        "c#",
        "csharp"
    ],

    "html": [
        "html"
    ],

    "css": [
        "css"
    ],

    "react": [
        "react",
        "reactjs",
        "react.js"
    ],

    "node.js": [
        "node.js",
        "nodejs"
    ],

    "flask": [
        "flask"
    ],

    "django": [
        "django"
    ],

    "tensorflow": [
        "tensorflow"
    ],

    "pytorch": [
        "pytorch"
    ],

    "pandas": [
        "pandas"
    ],

    "numpy": [
        "numpy"
    ],

    "matplotlib": [
        "matplotlib"
    ],

    "linux": [
        "linux"
    ],

    "aws": [
        "aws",
        "amazon web services"
    ],

    "azure": [
        "azure",
        "microsoft azure"
    ],

    "data analysis": [
        "data analysis",
        "data analytics"
    ],

    "data science": [
        "data science"
    ]
}


def extract_skills(text):

    text_lower = text.lower()

    found_skills = []

    for skill, variations in SKILLS.items():

        for variation in variations:

            if variation.lower() in text_lower:

                found_skills.append(skill)

                break

    return sorted(set(found_skills))


def compare_skills(cv_skills, job_skills):

    cv_set = set(cv_skills)

    job_set = set(job_skills)

    matched = cv_set.intersection(job_set)

    missing = job_set.difference(cv_set)

    return (
        sorted(matched),
        sorted(missing)
    )