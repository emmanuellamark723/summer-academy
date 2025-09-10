# Define a dictionary to store student names and their scores
students_scores = {
    "Alice": [85, 78, 92],
    "Bob": [56, 64, 58],
    "Charlie": [90, 88, 94],
    "Diana": [72, 70, 68],
    "Eve": [95, 98, 100]
}

# Function to calculate the average score of a student
def calculate_average(scores):
    return sum(scores) / len(scores)

# Function to identify students needing support
def identify_support_needed(students_scores, threshold=70):
    support_needed = []
    for student, scores in students_scores.items():
        average = calculate_average(scores)
        if average < threshold:
            support_needed.append((student, average))
    return support_needed

# Main program
print("Student Performance Tracker\n")
for student, scores in students_scores.items():
    avg_score = calculate_average(scores)
    print(f"{student}'s average score: {avg_score:.2f}")

# Identify students needing support
threshold = 70
students_needing_support = identify_support_needed(students_scores, threshold)

print("\nStudents needing additional support:")
if students_needing_support:
    for student, avg in students_needing_support:
        print(f"{student} - Average Score: {avg:.2f}")
else:
    print("All students are performing above the threshold!")
