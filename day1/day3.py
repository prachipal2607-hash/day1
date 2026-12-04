person = {"name": "Prachi", "city": "Mumbai"}
person["age"] = 20
print(person["age"])
print(person)
name=(person["name"])
city=(person["city"])
print(f"name is {name},city is {city}")
with open("me.txt","w") as f:
    f.write(f"name is {name},city is {city}")
with open("me.txt") as f:
    print(f.read())
class student:
    def __init__(self,name):
         self.name=name
    def greet(self):
        print(f"Hi, i am {self.name}")     
s=student("Prachi")
s.greet()  
a = student("Prachi")
b = student("Rahul")
c=student("shubhra")
c.greet()
a.greet()
b.greet()  