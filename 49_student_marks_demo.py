import student_marks

marks = [float(mark) for mark in input("Enter marks separated by spaces: ").split()]
total = student_marks.calculate_total(marks)
average = student_marks.calculate_average(marks)
print("Total:", total)
print("Average:", average)
print("Grade:", student_marks.calculate_grade(average))
