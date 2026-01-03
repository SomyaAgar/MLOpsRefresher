class chatbook:
    def __init__(self):
        
        self.username =''
        self.password =''
        self.loggedin =''
        self.menu()

    def menu(self):
        user_input =input ("""Welcome to chatbook !! How would you like to proceed ?
                           1. Press 1 to signup.
                           2. Press 2 to signIn.
                           3. Press 3 to write a post.
                           4. Press 4 to message a friend.
                           5. Press any other key to exit. 

                           -->""")
        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            self.my_post()
        elif user_input == "4":
            self.send_message()
        else:
            exit

    def signup(self):
        email = input("Enter your email here --->")
        pwd = input("Setup your password here --->")
        self.username = email
        self.password = pwd
        print("You have signed up successfully !!!")
        print("\n")
        self.menu()

    def signin(self):
        if self.username =='' and self.password =='':
            print("Please signup first by pressing 1 on Main menu !")
        else:
            uname = input("Enter your email/username here --->")
            pwd = input("Enter your password here --->")
            if uname == self.username and pwd == self.password:
                print("You have logged in successfully !!")
                self.loggedin = True
            else:
                print("Incorrect username or password !!")
        print("\n")
        self.menu()

    def my_post(self):
        if self.loggedin == True:
            message =input("What's on your mind today? Please type here: ")
            print(f"You message has been posted: {message}")
        else:
            print("Please signin first by pressing 2 on Main menu !")
        print("\n")
        self.menu()
    
    def send_message(self):
        if self.loggedin == True:
            message =input("Please type your message here: ")
            friend = input("Whom to send? ")
            print(f"You message: {message} has been sent to: {friend}")
        else:
            print("Please signin first by pressing 2 on Main menu !")
        print("\n")
        self.menu()

obj = chatbook()