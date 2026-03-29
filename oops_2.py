# Sample class with explicit initialization of objects/attributes

class Employee:
    #initialize the constructor (Initializes the attributes once an object/instance of the class is created)
    def __init__(self):
        #Explicit initialization of objects/attributes
        print("Starting the initialization of attributes")
        self.id = 101
        self.name = "Sivasankar Subramanian"
        self.location = "Deutschland"
        print("Initialization of attributes completed")
    
    # Define a method for the class    
    def hobby(self):
        print("Hobby of Siva is watching movies")

# create an obj/instance for the class Employee        
siva = Employee()    
    
print(type(siva))