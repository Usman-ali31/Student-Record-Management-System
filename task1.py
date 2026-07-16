import json
import os
file_name = "students.json"

def load_data():
    if os.path.exists(file_name):
        try:
            with open(file_name, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return{}
        return{}
    
def save_data(data):
    with open(file_name,"w") as file:
        json.dump(data,file,indent=4)

def add_student(data):
    print("\n Add New Student")
    roll_no = input("Enter your roll no: ").strip()

    if roll_no in data:
        print("This roll no already exists!")
        return
    
    name = input("Enter your name: ").strip()
    try:
        gpa = float(input("Enter GPA (0.0 - 4.0)"))
        if gpa < 0.0 or gpa > 4.0:
            print("Error Gpa must be between 0.0 and 4.0")
            return
    except ValueError:
        print("Invalid format please enter numbers!")
        return
    
    data[roll_no] = {"name": name, "gpa": gpa}
    save_data(data)
    print(f"Success: Student '{name}' added successfully!")

def search_student(data):
    print("\n Search Student")
    roll_no = input("Enter Roll Number to search: ").strip()
    if roll_no in data:
        student = data[roll_no]
        print(f"\nRecord Found:")
        print(f"• Roll No: {roll_no}")
        print(f"• Name: {student['name']}")
        print(f"• GPA: {student['gpa']}")
    else:
        print("[Error] Student record not found.")

def delete_student(data):
    print("\n--- Delete Student ---")
    roll_no = input("Enter Roll Number to delete: ").strip()
    if roll_no in data:
        removed_student = data.pop(roll_no)
        save_data(data)
        print(f"Success: Student '{removed_student['name']}' record deleted!")
    else:
        print("[Error] Student record not found.")

def update_student(data):
    print("\n Update student Record")
    roll_no = input("Enter Roll No! ").strip()
    if roll_no in data:
        print(f"Current Data -> Name: {data[roll_no]['name']}, GPA: {data[roll_no]['gpa']}")
        new_name = input("Enter new Name(leave blank to keep current): ").strip()
        new_gpa_input = input("Enter new gpa (Leave blank to keep current): ").strip()
        if new_name:
            data[roll_no]["name"] = new_name

        if new_gpa_input:
            try:
                new_gpa = float(new_gpa_input)
                if 0.0 <= new_gpa <= 4.0:
                    data[roll_no]["gpa"] = new_gpa
                else:
                    print("[Warning] Invalid GPA format. GPA not updated.")
            except ValueError:
                print("[Warning] Invalid GPA format. GPA not updated.")
        save_data(data)
        print("Success, Student record succesafully updated!")
    else:
        print("Student Record not found!")

def display_all_students(data):
    print("\n Display all students record, sorted by gpa.")
    if not data:
        print("No students record found! ")
        return
    
    student_list = []
    for roll_no, info in data.items():
        student_list.append([roll_no, info])
    n = len(student_list)
    for i in range (n):
        max_idx = i
        for j in range(i + 1, n):
            if student_list[j][1]["gpa"] > student_list[max_idx][1]["gpa"]:
                max_idx = j
        student_list[i], student_list[max_idx]=(
            student_list[max_idx],
            student_list[i],
        )
    print("-"*50)
    print(f"{'Roll No':<10} | {'Name':<25} | {'GPA':<5}")
    print("-" * 50)
    for student in student_list:
        roll = student[0]
        name = student[1]["name"]
        gpa = student[1]["gpa"]
        print(f"{roll:<10} | {name:<25} | {gpa:<5.2f}")
    print("-" * 50)

def main():
    student_database = load_data()
    if student_database is None:
        student_database = {}
    while True:

        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Search Student")
        print("5. Display All Records (Sorted by GPA)")
        print("6. Exit")

        choice = input("Enter Your choice: ").strip()
        if choice == "1":
            add_student(student_database)
        elif choice == "2":
            update_student(student_database)
        elif choice == "3":
            delete_student(student_database)
        elif choice == "4":
            search_student(student_database)
        elif choice == "5":
            display_all_students(student_database)
        elif choice == "6":
            print("Exiting System, Thank You!")
            break
        else:
            print("Error, Invalid choice, please select the correct option please! ")

if __name__ == "__main__":
    main()
