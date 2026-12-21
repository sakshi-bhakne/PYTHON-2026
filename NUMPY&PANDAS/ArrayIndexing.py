#Two dimensional array indexing:
import numpy as np
marks = np.array([
    [78,90,76,60],
    [73,90,97,67],
    [86,65,73,85]
])
print(marks)

average = marks.mean()
print("average: ",average)

print(marks[0,0])
print(marks[0,1])
print(marks[0,2])
print(marks[0,3])

# Accessing complete  row:
# marks of first student
print(marks[0, :])
print(marks[1, :])
print(marks[-1, :])

# marks subjectwise
print("Subject wise marks: ",marks[ :,0])

import numpy as np

marks = np.array([
    [78, 85, 90, 88],
    [65, 70, 75, 80],
    [90, 92, 85, 95],
    [55, 60, 65, 70]
])
# Q1. Display the marks of the first student.
print(marks[0])

# Q2. Display marks of all students in the first subject.
print(marks[:,0])

# Q3. Display the marks of the first two students.
print(marks[:2, :])

# Q4. Display the marks of the third student in the second subject.
# marks[row_start : row_stop, column_start : column_stop]

print(marks[2,1])

# Q6. Display the first three columns of all students.

print(marks[:,:3])