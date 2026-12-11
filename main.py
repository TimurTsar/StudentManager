#import some functions

from asyncio import exceptions
import json
from random import randint
import time

###########

#main class
class Main:
    print('Initializing...')
    time.sleep(randint(1, 3))
    def __init__(self):
        with open('students.json', 'r') as file:
            self.students = json.load(file) #importing students from json file
            print('Students loaded successfully.')
            time.sleep(1) #just for fun, to make it look like the program is doing something :)

#class for operations with students
class ManagerStudents(Main):
    def add_students(self, name, age, grade):
        student = {
            'name': name,
            'age': age,
            'grade': grade,
            'id': randint(1000, 9999)
        }
        self.students.append(student)
        with open('students.json', 'w') as file:
            json.dump(self.students, file, indent=4)
            print(f'Student {name} added successfully with ID {student["id"]}.')

    def ShowStudents(self):
        with open('students.json', 'r') as file:
            students = json.load(file)
            for student in students:
                print('-'*20)
                print(f'ID: {student['id']}, \nName: {student['name']}, \nAge: {student['age']}\nGrade: {student['grade']}')
                print('-'*20)

    def RemoveStudent(self, idr):
        for i in self.students:
            if i['id'] == idr:
                self.students.remove(i)
                with open('students.json', 'w') as file:
                    json.dump(self.students, file) 
                print(f'Student with ID {idr} has been removed.')
                return
        raise exceptions.NotFoundError(f'Student with ID {idr} not found.')

#our menu class
class Menu(ManagerStudents):
    def __init__(self):
        super().__init__()

    def menu(self):        
        status = True
        while status ==True:
            print('Possible operations: Add student (AS), Show all students (SS), Remove student using ID (RS), Exit (E)')
            ask = input('What kind of operation do you prefer?: ').lower()
            if ask == 'as':
                try:
                    name = input('Type the name: ')
                    age = int(input('Type the age: '))
                    grade = input('Type the grade: ')
                    self.add_students(name, age, grade)
                except ValueError:
                    print('The age must be integer!')
            elif ask == 'ss':
                try:
                    self.ShowStudents()
                except FileNotFoundError as e: 
                    print(e)
            elif ask == 'rs':
                try:
                    id = int(input('Type the ID of the student you want to remove: '))
                    print(f'Are you sure you want to remove the student with ID {id}? (Y/N)')
                    confirm = input().lower()
                    if confirm == 'y':
                        self.RemoveStudent(idr=id)
                    elif confirm == 'n':
                        print('Operation cancelled.')
                        time.sleep(1)
                    else:
                        print('Invalid option. Operation cancelled.')
                        break
                except ValueError:
                    print('The ID must be integer!')
                except exceptions.NotFoundError as e:
                    print(e)
            elif ask == 'e':
                print('Exiting...')
                status = False
            else:
                print('Invalid operation. Try again, please.')

#starting the menu
Menu().menu()
