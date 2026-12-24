courses = {
    "Machine Learning": {"ai", "maths", "python"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"networks", "security", "linux"},
    "Data Science": {"data", "maths", "python"},
    "Cloud Computing": {"networks", "linux", "cloud"},
}

def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in courses.items()}
    ranked = sorted(scores.items(), key=lambda item: -item[1])
    return [(c, s) for c, s in ranked if s > 0]

text = input("Enter interests/skills (comma separated): ")
interests = {w.strip().lower() for w in text.split(",")}
result = recommend(interests)

if result:
    print("Recommended electives:")
    for course, score in result:
        print(f"  {course} (matched {score})")
else:
    print("No matching course found.")