scores = {
    "Bob": 95,
    "Charlie": 72,
    "Diana": 91,
    "Ethan": 79,
    "Alice": 88,
}

total = 0
for score in scores.values():
    total += score

average = total / len(scores)
print(f"Class average: {average}")

top_student = max(scores, key = scores.get)
bottom_student = min(scores, key = scores.get)

print(f"Top scorer: {top_student} ({scores[top_student]})")
print(f"Bottom scorer: {bottom_student} ({scores[bottom_student]})")

student_name = input("Enter a student name to look up: ")
grade = scores.get(student_name)

if grade is not None:
    print(f"{student_name}'s score is {grade}.")
else:
    print(f"Could not find '{student_name}' in the grade book.")