# Initiate a class
class employee:
    # initialize constructor
    def __init__(self, emp_id, name, salary, designation):
        self.id = emp_id
        self.name = name
        self.salary = salary
        self.designation = designation
    # define a method for the class employee   
    def report(self):
        print(f"{self.name} is submitting an report")

# create an object/instance of the class
siva = employee(101, "Sivasankar Subramanian", "$4000", "Data Scientist")

print(siva.name)
siva.report()