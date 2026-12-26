# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 14: University Course Advisory System - recommends elective courses
from student interests and skills using weighted rule matching.

Run:  python P14_course_advisory.py
"""

ELECTIVES = {
    "Machine Learning":      {"interests": {"ai", "data", "maths"},       "skills": {"python", "statistics"}, "min_cgpa": 7.0},
    "Web Development":       {"interests": {"design", "web", "internet"}, "skills": {"html", "javascript"},    "min_cgpa": 6.0},
    "Cyber Security":        {"interests": {"security", "networks"},      "skills": {"linux", "networking"},   "min_cgpa": 6.5},
    "Data Visualization":    {"interests": {"data", "design"},            "skills": {"python", "excel"},      "min_cgpa": 6.0},
    "Robotics":              {"interests": {"hardware", "ai", "automation"}, "skills": {"c", "electronics"},   "min_cgpa": 7.0},
    "Mobile App Development":{"interests": {"mobile", "design", "web"},   "skills": {"java", "javascript"},   "min_cgpa": 6.0},
    "Cloud Computing":       {"interests": {"internet", "networks", "data"}, "skills": {"linux", "networking"},"min_cgpa": 6.5},
}

INTEREST_WEIGHT, SKILL_WEIGHT = 2, 1      # interests matter more than skills


def recommend(student, top_n=3):
    interests = {i.lower() for i in student["interests"]}
    skills = {s.lower() for s in student["skills"]}
    results, blocked = [], []
    for course, req in ELECTIVES.items():
        if student["cgpa"] < req["min_cgpa"]:                   # eligibility rule
            if interests & req["interests"]:
                blocked.append(course)
            continue
        matched_i = interests & req["interests"]
        matched_s = skills & req["skills"]
        score = INTEREST_WEIGHT * len(matched_i) + SKILL_WEIGHT * len(matched_s)
        if score > 0:
            results.append((score, course, sorted(matched_i), sorted(matched_s)))
    results.sort(key=lambda r: (-r[0], r[1]))
    return results[:top_n], blocked


def show(student):
    print(f"\nStudent: {student['name']}  | CGPA {student['cgpa']}")
    print(f"  Interests: {', '.join(student['interests'])}")
    print(f"  Skills   : {', '.join(student['skills'])}")
    recs, blocked = recommend(student)
    if not recs:
        print("  -> No eligible elective found.")
    if blocked:
        print(f"  (Matches interests but CGPA below requirement: {', '.join(blocked)})")
    for rank, (score, course, mi, ms) in enumerate(recs, 1):
        print(f"  {rank}. {course:<24} score={score}  (interests: {mi}, skills: {ms})")


def main():
    students = [
        {"name": "Ravi",  "cgpa": 8.4, "interests": ["AI", "Data", "Maths"],    "skills": ["Python", "Statistics"]},
        {"name": "Priya", "cgpa": 7.2, "interests": ["Design", "Web"],          "skills": ["HTML", "JavaScript"]},
        {"name": "Amit",  "cgpa": 6.8, "interests": ["Security", "Networks"],   "skills": ["Linux"]},
        {"name": "Neha",  "cgpa": 5.5, "interests": ["Hardware", "AI"],         "skills": ["C"]},
    ]
    for s in students:
        show(s)


if __name__ == "__main__":
    main()
