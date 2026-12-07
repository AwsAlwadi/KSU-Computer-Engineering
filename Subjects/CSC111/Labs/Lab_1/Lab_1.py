# lab1.py - Student Average Marks

name = input("Enter your name: ").strip().title()
first_mark = float(input("Enter your first mark: "))
last_mark = float(input("Enter your last mark: "))

average = (first_mark + last_mark) / 2

print(f"student name: {name}")
print(f"average marks: {average}")