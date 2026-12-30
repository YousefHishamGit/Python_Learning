students = {
    "Ahmed": [90, 88, 98],
    "Mohamed": [70, 85, 90],
    "Ali": [70, 65, 80]
}

def add_student(name,degrees):
    print("#### Add Student ####")
    students[name]=degrees
    print("Added Successfully")
    print("#####################")

def show_students():
    print("#### Show Student ####")
    for i,(name,degrees) in enumerate(students.items(),start=1):
        avg=sum(degrees)/len(degrees)
        print(f"{i}- {name} ,{degrees} ,Avg={avg:.2f}%")
    print("#####################")

def search_student(name):
    clean_name = name.strip().capitalize()
    degrees = students.get(clean_name)
    if degrees is None:
        print(f"Student '{name}' not found.")
        return
    avg = sum(degrees) / len(degrees)
    print(f"{clean_name}: {degrees} | Avg: {avg:.2f}%")

def calculate_average(name):
    clean_name = name.strip().capitalize()
    degrees = students.get(clean_name)
    avg = sum(degrees) / len(degrees)
    print(f"Avg = {avg:.2f}%") 
    return avg

def get_top_student():
   top_name,top_degree=max(
       students.items(),key= lambda item:sum(item[1])/len(item[1]) if item[1] else 0
   )
   avg=sum(top_degree) / len(top_degree)
   print(f"Top Student: {top_name} | Degrees: {top_degree} | Avg: {avg:.2f}")

def delete_student(name):
    del students[name]

def show_the_Rate():
    for name in students:
        avg= calculate_average(name)
        if avg >= 90:
            grade = "A"
        elif avg >= 80:
            grade = "B"
        elif avg >= 70:
            grade = "C"
        elif avg >= 60:
            grade = "D"
        else:
            grade = "F"
        print(f"{name} the Grade: {grade}")


def run():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Search Student")
        print("4. Calculate Student Average")
        print("5. Show Top Student")
        print("6. Delete Student")
        print("7. Show Grades")
        print("8. Exit")
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            raw_degrees = input("Enter degrees separated by space: ").split()
            try:
                degrees = [float(d) for d in raw_degrees]
                add_student(name, degrees)
            except ValueError:
                print("Invalid degrees. Please enter numbers only.")
        elif choice == "2":
            show_students()
        elif choice == "3":
            name = input("Enter student name to search: ")
            search_student(name)
        elif choice == "4":
            name = input("Enter student name: ")
            calculate_average(name)
        elif choice == "5":
            get_top_student()
        elif choice == "6":
            name = input("Enter student name to delete: ")
            delete_student(name)
        elif choice == "7":
            show_the_Rate()    
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")

run()