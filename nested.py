class Company:

    class Employee:
        print("this is the first class ")
        def __init__(self,name, position):
            self.name = name
            self.position = position
        def __str__(self):
            s = f"{self.name} {self.position}"
    def __init__(self,company_name):
        self.name = company_name
        self.employees=[]
    
    def add_employee(self, name,position):
        self.employees.append(self.Employee(name,position))
    def list_employees():
        pass
company = Company("pizza pizza")    
print(company.name)
company.add_employee("john","manager")
company.add_employee("doe","chef")