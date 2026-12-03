
import requests
import matplotlib.pyplot as plt

# Fetch student data from API
url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url)
data = response.json()

print("Student data fetched successfully!")
print("Total students:", len(data))

# Subjects to calculate average scores
subjects = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score"
]

# Calculate average score for each subject
averages = {}

for subject in subjects:
    total = sum(student[subject] for student in data)
    average = total / len(data)
    averages[subject] = average

# Display average scores
print("\nAverage scores:")

for subject, average in averages.items():
    print(subject, ":", round(average, 2))



# Prepare subject names and average scores
subject_names = [subject.replace("_score", "").capitalize()
                 for subject in averages.keys()]

average_scores = list(averages.values())

# Create bar chart
plt.bar(subject_names, average_scores)

plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.title("Average Student Scores by Subject")

plt.ylim(0, 100)
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()
