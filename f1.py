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

name = str(input("Enter your name pls: "))
if name:
    print(f"Thank You! {name}")
else:
    print("Error")

age = 0
while(not age):
    age = int(input("Please Enter Your Age: "))
    if age < 18:
        print("Access Denide")
        break

    else:
        print("Welcome!")
