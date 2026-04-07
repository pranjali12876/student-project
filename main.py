students = []

def add_student():
    name = input("Enter name: ")
    students.append(name)

def display():
    print("Students:", students)

while True:
    print("1.Add 2.Display 3.Exit")
    ch = input("Enter choice: ")
    
    if ch == '1':
        add_student()
    elif ch == '2':
        display()
    else:
        break