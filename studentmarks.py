import numpy as np

marks = np.random.randint(0, 101, 50)

print("marks of 50 students:", marks)
average_marks = np.mean(marks)
highest_marks = np.max(marks)
lowest_marks = np.min(marks)

print("average marks:", average_marks)
print("Highest marks:", highest_marks)
print("Lowest marks:", lowest_marks)