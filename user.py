
#task1
class User:
    def __init__(self):
        self.__user_name = ""
        self.__pwd = ""

    def set_user(self, user_name, pwd):
        self.__user_name = user_name
        self.__pwd = pwd

    def get_user(self):
        return self.__user_name

    def register(self):
        print("Registering user:", self.__user_name)

    def login(self):
        print("Logging in:", self.__user_name)

#TASK2 Inheritance (User → Student, Faculty)

    # Parent class
class User:
    def register(self):
        print("User registered")

    def login(self):
        print("User logged in")


# Child class 1
class Student(User):
    def student_greet(self):
        print("Hello Student")


# Child class 2
class Faculty(User):
    def faculty_greet(self):
        print("Hello Faculty")


# Multilevel inheritance
class TempFaculty(Faculty):
    def tempFaculty_greet(self):
        print("Hello Temp Faculty")

s = Student()
f = Faculty()
t = TempFaculty()

# Child accessing parent methods
s.register()
s.login()
s.student_greet()

print("-----")

f.register()
f.login()
f.faculty_greet()

print("-----")

t.register()
t.login()
t.faculty_greet()
t.tempFaculty_greet()

#Task 3: Method Overriding

# Parent class
class User:
    def greet(self):
        print("Welcome User")


# Child class 1
class Student(User):
    def greet(self):  # overrides parent method
        print("Welcome Student")


# Child class 2
class Faculty(User):
    def greet(self):  # overrides parent method
        print("Welcome Faculty")

student = Student()
faculty = Faculty()

# Method overriding in action
student.greet()  
faculty.greet()  

#Task 4: Method Chaining
class User:
    def register(self):
        print("registered")
        return self  # return self to allow chaining

    def login(self):
        print("logined")
        return self

    def greet(self):
        print("enjoy everyone")
        return self

user = User()
user.login().greet().register()

#Task 5: Combined Task (Real-Time)
# Parent class
class User:
    users_count = 0  

    def __init__(self, user_name, pwd):
        self.__user_name = user_name  
        self.__pwd = pwd              
        User.users_count += 1     

    def set_user(self, user_name, pwd):
        self.__user_name = user_name
        self.__pwd = pwd
        return self  # for chaining

    def get_user(self):
        return self.__user_name

    # methods with chaining
    def register(self):
        print(f"Registering user: {self.__user_name}")
        return self

    def login(self):
        print(f"Logging in: {self.__user_name}")
        return self

    def greet(self):
        print("Welcome User")
        return self


# Child class Student
class Student(User):
    def greet(self):  # method overriding
        print("Welcome Student")
        return self


# Child class Faculty
class Faculty(User):
    def greet(self):  # method overriding
        print("Welcome Faculty")
        return self


# Multilevel inheritance: TempFaculty
class TempFaculty(Faculty):
    def greet(self):  # optional overriding
        print("Welcome Temp Faculty")
        return self

s = Student("asha", "3467")
f = Faculty("sujay", "abcd")
t = TempFaculty("saitej", "xyz")

# Method chaining
s.login().greet().register()
f.login().greet().register()
t.login().greet().register()

# Show class variable
print("Total users created:", User.users_count)