# To create a class "Programmer" for storing info of programmers.

class programmer :
    company = 'Microsoft'
    
    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

info = programmer("Saim", 500000, 8055)
print(info.name, info.salary, info.pin)

info1 = programmer("unknown", 500000, 8055)
print(info1.name, info1.salary, info1.pin)


# To create a class capable of square, cube and square root of a number.

class calculator :
    def __init__(self, n):
        self.n = n

    def square(self) :
        print(f"The square is {self.n * self.n}")

    def cube(self) :
        print(f"The cube is {self.n * self.n * self.n}")

    def squareRoot(self) :
        print(f"The square root is {self.n ** 1 / 2}")

    @staticmethod
    def greet() :
        print("Hello")

a = calculator(4)
a.greet()
a.cube()


# To create a class to book a railway ticket, check status and fare info.

from random import randint

class train :

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to) :
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}.")

    def status(self) :
        print(f"Train no: {self.trainNo} is running on time.")

    def fareInfo(self, fro, to) :
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222, 5555)}.")

t = train(8055001)
t.book("Sargodha", "Islamabad")
t.status()
t.fareInfo("Sargodha", "Islamabad")
