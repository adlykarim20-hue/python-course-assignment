#Deduction On The Invoice Is Bigger Than 100 SAR.
#Input From User
Total_Purchase =float(input("Please Enter The Total Purchase Amount : "))
if Total_Purchase <100:
    print("Discount Rate Is 0")
elif Total_Purchase <150:
    print("Discount Rate Is 10%")
else:
    print("Discount Rate Is 20%")