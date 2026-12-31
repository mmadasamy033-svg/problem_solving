def maxsalary(employees, salary):

    max_index = 0

    for i in range(1, len(salary)):
        if salary[i] > salary[max_index]:
            max_index = i

    print(employees[max_index])


emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]

maxsalary(emp_names, salary)