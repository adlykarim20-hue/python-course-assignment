price= float(input("Enter Your Price : ")) #أدخل السعر
taxis_percentage=float(input("Enter Your Taxis Percentage : ")) #أدخل نسبة الضريبة
taxis_amount=price * (taxis_percentage/100) #هيحسب هنا الضريبة كام
total_price=price + taxis_amount #هيحسب هنا السعر شامل الضريبة
print(f"The Taxis Amount is {taxis_amount} SAR,And The Total Price Will Be {total_price} SAR") #هنا هيطبع بقي
