print("Hello World V1")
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
