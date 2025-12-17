#Calculate Sum Of 2 Numbers And Check If The Sum Is Bigger Than 100 Or No!.
#Input From User
num1 =float(input("Please Enter The First Number : "))
num2 =float(input("Please Enter The Second Number : "))
#Calculate The Sum
total = num1 + num2
if total >100:
    print("Total Is Bigger Than 100")
elif total < 100:
    print("Total Is Small Than 100")
else:
    print("Total Is Equal 100")