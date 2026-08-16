print("Hello and Welcome to my Test V1")
password = "0"
Checkpassword = "1"

while(password != Checkpassword):
    password = str(input("Please create your password: "))
    Checkpassword = str(input("Please Re-write your password: "))
    if password == Checkpassword:
        print("Nice!, Now to the next step :)")
        break
    else:
        print("""Please make sure your password matches the verfication password!
              ! Try Again ! """)



