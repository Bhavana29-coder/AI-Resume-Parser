skills_list = [

    "python",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "tensorflow",
    "pytorch",
    "power bi",
    "tableau",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "data analysis",
    "html",
    "css",
    "javascript",
    "git",
    "excel",
    "opencv",
    "scikit-learn"

]


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills_list:

        if skill in text:

            found_skills.append(skill)

    return list(set(found_skills))
