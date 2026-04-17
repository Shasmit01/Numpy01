import numpy as np

marks = np.random.randint(0, 101, 50)
matrix = marks.reshape(10, 5)

print("Marks of 50 students in a 10*5 matrix:", matrix)
average_marks = np.mean(matrix)
highest_marks = np.max(matrix)
lowest_marks = np.min(matrix)

print("Average marks:", average_marks)
print("Highest marks:", highest_marks)
print("Lowest marks:", lowest_marks)
