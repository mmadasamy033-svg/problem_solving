def passing_marks_list(marks):

    passing_marks = []

    for i in range(0, len(marks)):
        if marks[i] >= 40:
            passing_marks.append(marks[i])

    print(passing_marks)


marks = [25, 65, 80, 35, 90, 40]

passing_marks_list(marks)