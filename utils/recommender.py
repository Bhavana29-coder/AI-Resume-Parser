from utils.skill_extractor import extract_skills


def get_missing_skills(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(job_description)

    missing_skills = list(set(jd_skills) - set(resume_skills))

    return missing_skills