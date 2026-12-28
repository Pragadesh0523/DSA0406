import numpy as np

student_scores=np.array([
    [85,90,78,80],
    [75,88,82,70],
    [90,95,85,88],
    [80,85,90,75]
])

subject_avg=np.mean(student_scores,axis=0)
subjects=["Math","Science","English","History"]

for i in range(4):
    print(subjects[i],"Average:",subject_avg[i])
highest_index = np.argmax(subject_avg)

print("Subject with highest average:",subjects[highest_index])
print("Highest Average:",subject_avg[highest_index])