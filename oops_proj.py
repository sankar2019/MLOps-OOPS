class chatbook:
    def __init__(self):
        self.email = '' 
        self.password = '' 
        self.loggedin = False
        
        self.menu()
        
    def menu(self):
        user_input = input("""Welcome to Chatbook!! How would you like to proceed? \n
                           1. Press 1 to Signup \n
                           2. Press 2 to Signin \n
                           3. Press 3 to write a post \n
                           4. Press 4 to message a friend \n
                           5. Press 5 to exit\n""")
        # The """ in the user_input is used with input() to create a clean, multi-line instruction for the user. 
        # This will allow terminal to display the entire block exactly as formatted, looking more professional
        
        if user_input == '1':
            self.signup()
        elif user_input == '2':
            self.signin()
        elif user_input == '3':
            self.post()
        elif user_input == '4':
            self.message()
        elif user_input =='5':
            exit()
            
    def signup(self):
        email = input("Enter you email address: ")
        password = input("Setup your password: ")
        self.email = email
        self.password = password
        print("You have setup your account successfully!!! \n")
        self.menu()
        
    def signin(self):
        if self.email == '' and self.password == '':
            print("You have not setup your account yet. Kindly set it up before logging in")
            self.signup()
        else:
            email = input("Enter your email here: ")
            password = input("Enter your password here: ")
            self.loggedin = True
            print("You have logged in successfully!!!")
            self.menu()

    def post(self):
        if self.loggedin == False:
            print("You have not logged in to post a message. Kindly sign in to post!")
            self.menu()
        else:
            user_post = input("Enter your post here: ")
            print(f"Thank you for your post! '{user_post}'")
            self.menu()
            
    def message(self):
        if self.loggedin == False:
            print("You have not logged in to message your friend. Kindly sign in to send a message!")
            self.menu()
        else:
            msg = input("Enter your message to your friend here: ")
            print(f"Your message to your friend is '{msg}'")
            self.menu()
    
chatbook()