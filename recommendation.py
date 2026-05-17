def recommend(skills):
    skills = [s.strip().lower() for s in skills]

    if "python" in skills and "ml" in skills:
        return "Data Scientist - Learn Deep Learning and Pandas"

    elif "html" in skills and "css" in skills:
        return "Web Developer - Learn JavaScript and React"

    elif "java" in skills:
        return "Software Developer - Learn DSA"

    else:
        return "Start with Python and Web Development"
    skills = [s.strip().lower() for s in skills]

    if "python" in skills and "ml" in skills:
        return "Data Scientist"
    elif "html" in skills and "css" in skills:
        return "Web Developer"
    elif "java" in skills:
        return "Software Engineer"
    else:
        return "AI Explorer / Beginner Path"