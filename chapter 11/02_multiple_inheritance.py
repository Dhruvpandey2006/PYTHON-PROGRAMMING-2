class Employee:
    company = "ITC"
    name = "Default"

    def show(self):
        print( f" The name of the Employee is {self.name} and the company is {self.company}")
        


class coder:
    language = "Python"

    def printlanguages(self):
        print(f"out of all the languages here is your language: {self.language}")


class Programmer(Employee, coder):
    company = "ITC Infotech"

    def showlanguage(self):
        print(f" The name is {self.company} and he is good with {self.language} language")


a = Employee()
c = coder()
b = Programmer()

b.show()
b.printlanguages()
b.showlanguage()


print(a.company,c.language, b.company)
