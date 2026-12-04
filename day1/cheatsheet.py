# f-string: put variables inside text
name = "Prachi"
print(f"Hello {name}")
# write to a file
with open("me.txt", "w") as f:
    f.write("hello")

# read from a file
with open("me.txt") as f:
    print(f.read())

class Student:                    # blueprint called Student
    def __init__(self, name):     # runs once when a student is created
        self.name = name          # store the name inside THIS student

    def greet(self):              # something a student can do
        print(f"Hi, I am {self.name}")   # use THIS student's name

s = Student("Prach")   # create one student named Prach
s.greet()              # make that student greet

