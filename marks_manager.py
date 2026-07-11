class Student:
    def __init__(self, roll_no, name, marks_dict):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks_dict  # Dictionary to store subject: marks
        self.total = sum(marks_dict.values())
        self.percentage = self.total / len(marks_dict)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.percentage >= 90: return "A+"
        elif self.percentage >= 80: return "A"
        elif self.percentage >= 70: return "B"
        elif self.percentage >= 60: return "C"
        elif self.percentage >= 50: return "D"
        else: return "Fail"

    def display_report_card(self):
        print(f"\n--- Report Card for Roll No: {self.roll_no} ---")
        print(f"Name: {self.name}")
        print("-" * 30)
        for subject, score in self.marks.items():
            print(f"{subject}: {score}")
        print("-" * 30)
        print(f"Total Marks: {self.total}")
        print(f"Percentage : {self.percentage:.2f}%")
        print(f"Final Grade: {self.grade}")


def main():
    student_records = {}
    subjects = ["Physics", "Chemistry", "Mathematics", "English", "Computer Science"]

    while True:
        print("\n" + "="*35)
        print("   COLLEGE MARKS MANAGEMENT SYSTEM   ")
        print("="*35)
        print("1. Enter Student Marks")
        print("2. Search Student Report Card")
        print("3. View All Students Summary")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")

        if choice == '1':
            roll_no = input("Enter Student Roll Number: ")
            if roll_no in student_records:
                print("\n❌ Roll Number already exists!")
                continue
            
            name = input("Enter Student Name: ")
            marks_dict = {}
            print("\nEnter marks out of 100:")
            
            try:
                for sub in subjects:
                    score = float(input(f"   {sub}: "))
                    if score < 0 or score > 100:
                        print("❌ Invalid marks! Must be between 0 and 100.")
                        break
                    marks_dict[sub] = score
                else:
                    student_records[roll_no] = Student(roll_no, name, marks_dict)
                    print("\n🎉 Student records saved successfully!")
            except ValueError:
                print("\n❌ Invalid input! Please enter numbers only.")

        elif choice == '2':
            roll_no = input("Enter Roll Number to search: ")
            if roll_no in student_records:
                student_records[roll_no].display_report_card()
            else:
                print("\n❌ Student record not found!")

        elif choice == '3':
            if not student_records:
                print("\n📂 No student records available!")
            else:
                print("\n" + "-"*55)
                print(f"{'Roll No':<10} | {'Name':<20} | {'Percentage':<12} | {'Grade':<5}")
                print("-"*55)
                for stud in student_records.values():
                    print(f"{stud.roll_no:<10} | {stud.name:<20} | {stud.percentage:<11.2f}% | {stud.grade:<5}")

        elif choice == '4':
            print("\nExiting system. Have a great day ahead!")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
