def calculate_average(marks):
    if len(marks) == 0:
        return None
    return sum(marks)/len(marks)

def classify_performance(average):
    if average >= 80:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 60:
        return "Satisfactory"
    else:
        return "Needs Improvement"
    
def display_report(students):
    if len(students) == 0:
        print("No student to report.")
        return
    
    for student in students:
        if any(mark > 100 or mark<0 for mark in student[2]):
                print("ID:", student[0],
                "\nName:", student[1],
                "\nInvalid mark found.\n")
                continue

        avg = calculate_average(student[2])
        if avg is None:
            print("ID:", student[0],
                  "\nName:", student[1],
                  "\nNo marks\n")
            continue
        
        category = classify_performance(avg)

        print("ID:", student[0],
              "\nName:", student[1],
              "\nAverage:", avg,
              "\nPerformance Category:", category, "\n")

students = [
    [201, "Amina", [78, 85, 190]],
    [202, "Rahim", [65, 70, 68]],
    [203, "Nadia", [92, 88, 95]],
    [204, "Hasan", [55, 60, 65]],
    [205, "Tania", [80, 80, 80]]
]

display_report(students)