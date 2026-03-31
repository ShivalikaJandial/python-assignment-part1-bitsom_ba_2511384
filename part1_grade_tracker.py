class Student:
    def __init__(self, name: str, roll: str, marks_str: str):
        self.name = self._extract_name(name)
        self.roll = self._extract_roll(roll)
        self.marks = self._extract_marks(marks_str)

        self.TICK = "\u2713"
        self.CROSS = "\u2717"

    def _extract_name(self, name: str) -> str:
        name = name.strip()
        name = " ".join(name.split())

        return " ".join(word.capitalize() for word in name.split())

    def _extract_roll(self, roll: str) -> int:
        return int(roll.strip())

    def _extract_marks(self, marks_str: str) -> list:
        marks = []

        for mark in marks_str.split(","):
            marks.append(int(mark.strip()))

        return marks

    def is_valid_name(self) -> bool:
        for word in self.name.split():
            if not word.isalpha():
                return False

        return True

    def print_validation(self):
        if self.is_valid_name():
            print(f"{self.TICK} Valid name")
        else:
            print(f"{self.CROSS} Invalid name")

    def print_profile(self):
        print("=" * 32)
        print(f"Student : {self.name}")
        print(f"Roll No : {self.roll}")
        print(f"Marks   : {self.marks}")
        print("=" * 32)


class SubjectRecord:
    def __init__(self, subject: str, marks: int):
        self.subject = subject
        self.marks = marks

    def get_grade(self) -> str:
        if 90 <= self.marks <= 100:
            return "A+"
        elif 80 <= self.marks <= 89:
            return "A"
        elif 70 <= self.marks <= 79:
            return "B"
        elif 60 <= self.marks <= 69:
            return "C"
        else:
            return "F"


class ClassRecord:
    def __init__(self, name: str, marks: list):
        self.name = name
        self.marks = marks

    def get_average(self) -> float:
        total = 0

        for mark in self.marks:
            total += mark

        return round(total / len(self.marks), 2)

    def get_status(self) -> str:
        if self.get_average() >= 60:
            return "Pass"
        else:
            return "Fail"


def task_1_data_parsing_and_profile_cleaning():
    print("\nTASK 1 - DATA PARSING & PROFILE CLEANING")
    print("-" * 50)

    raw_students = [
        {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
        {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
        {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
        {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
        {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
    ]

    students = []

    for raw_student in raw_students:
        student = Student(
            raw_student["name"],
            raw_student["roll"],
            raw_student["marks_str"]
        )
        students.append(student)

        print(f"\n{student.name}")
        student.print_validation()
        student.print_profile()


    for student in students:
        if student.roll == 103:
            print("\nStudent with Roll No 103")
            print(student.name.upper())
            print(student.name.lower())


def task_2_marks_analysis():
    print("\nTASK 2 - MARKS ANALYSIS USING LOOPS & CONDITIONALS")
    print("-" * 50)

    student_name = "Ayesha Sharma"
    subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
    marks = [88, 72, 95, 60, 78]

    subject_records = []

    for index in range(len(subjects)):

        record = SubjectRecord(subjects[index], marks[index])
        subject_records.append(record)

    print(f"Student Name: {student_name}\n")

    for record in subject_records:
        print(f"{record.subject:<10} -> {record.marks:<3} -> {record.get_grade()}")

    total_marks = 0

    for record in subject_records:
        total_marks += record.marks

    average_marks = round(total_marks / len(subject_records), 2)
    highest_record = subject_records[0]

    for record in subject_records:
        if record.marks > highest_record.marks:
            highest_record = record

    lowest_record = subject_records[0]

    for record in subject_records:
        if record.marks < lowest_record.marks:
            lowest_record = record

    print("\nSummary")
    print(f"Total Marks            : {total_marks}")
    print(f"Average Marks          : {average_marks}")
    print(f"Highest Scoring Subject: {highest_record.subject} ({highest_record.marks})")
    print(f"Lowest Scoring Subject : {lowest_record.subject} ({lowest_record.marks})")

    new_subjects_added = 0

    print("\nEnter new subjects and marks")
    print("Type 'done' as the subject name to stop")

    while True:
        subject_name = input("\nEnter subject name: ").strip()

        if subject_name.lower() == "done":
            break

        marks_input = input("Enter marks (0-100): ").strip()

        try:
            new_marks = int(marks_input)

            if new_marks < 0 or new_marks > 100:
                print("Warning: marks must be between 0 and 100")
                continue


            subject_records.append(SubjectRecord(subject_name, new_marks))
            new_subjects_added += 1

        except ValueError:
            print("Warning: invalid marks input")

    updated_total = 0

    for record in subject_records:
        updated_total += record.marks

    updated_average = round(updated_total / len(subject_records), 2)

    print("\nUpdated Result")
    print(f"New subjects added: {new_subjects_added}")
    print(f"Updated Average  : {updated_average}")


def task_3_class_performance_summary():
    print("\nTASK 3 - CLASS PERFORMANCE SUMMARY")
    print("-" * 50)

    class_data = [
        ("Ayesha Sharma", [88, 72, 95, 60, 78]),
        ("Rohit Verma",   [55, 68, 49, 72, 61]),
        ("Priya Nair",    [91, 85, 88, 94, 79]),
        ("Karan Mehta",   [40, 55, 38, 62, 50]),
        ("Sneha Pillai",  [75, 80, 70, 68, 85]),
    ]

    class_records = []

    for name, marks in class_data:

        class_records.append(ClassRecord(name, marks))

    print(f"{'Name':<18} | {'Average':<7} | {'Status'}")
    print("-" * 40)

    passed_count = 0
    failed_count = 0

    topper = class_records[0]
    total_average_sum = 0

    for record in class_records:
        average = record.get_average()
        status = record.get_status()

        if status == "Pass":
            passed_count += 1
        else:
            failed_count += 1

        if average > topper.get_average():
            topper = record

        total_average_sum += average

        print(f"{record.name:<18} | {average:<7.2f} | {status}")

    class_average = round(total_average_sum / len(class_records), 2)

    print("\nClass Summary")
    print(f"Passed Students : {passed_count}")
    print(f"Failed Students : {failed_count}")
    print(f"Class Topper    : {topper.name} ({topper.get_average()})")
    print(f"Class Average   : {class_average}")

def task_4_string_manipulation_utility():
    print("\nTASK 4 - STRING MANIPULATION UTILITY")
    print("-" * 50)

    essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

    clean_essay = essay.strip()
    print("1. Stripped Essay:")
    print(clean_essay)

    title_case_essay = clean_essay.title()
    print("\n2. Title Case:")
    print(title_case_essay)

    python_count = clean_essay.count("python")
    print("\n3. Count of 'python':")
    print(python_count)

    replaced_essay = clean_essay.replace("python", "Python 🐍")
    print("\n4. Replaced Essay:")
    print(replaced_essay)

    sentences = clean_essay.split(". ")
    print("\n5. Sentences List:")
    print(sentences)

    print("\n6. Numbered Sentences:")
    for index in range(len(sentences)):
        sentence = sentences[index]

        if not sentence.endswith("."):
            sentence += "."

        print(f"{index + 1}. {sentence}")

def main():
    task_1_data_parsing_and_profile_cleaning()
    task_2_marks_analysis()
    task_3_class_performance_summary()
    task_4_string_manipulation_utility()

if __name__ == "__main__":
    main()