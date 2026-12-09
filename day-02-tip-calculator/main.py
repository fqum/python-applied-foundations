#The Final project of the day 02
print("Welcome to the tip calculator")
bill = float(input("What was the total bill? $"))
tip = float(input("How much tip would you like to give 10 , 12 or 15? "))
person = int(input("How mant pepole to split the bill? "))
tip = tip / 100 * bill
the_tip_per =  bill + tip 
the_split = the_tip_per / person 
the_split = round(the_split , 2)
print(f"your split is {the_split}")
print(f"The total bill is : $ {bill+tip}")
#The project with course ends here.

#This is my own addition.
coupon = input("Enter The cobon For The 40% Discount : ")
if coupon == "Day02":
 discount = bill * 0.40 
 new_bill = bill + tip - discount 
 discount = round(discount , 2)
 print(f"Apllied Your New bill is {new_bill}")
 print(f"Your split Bill after The discount : ${new_bill / person}")
else :
 print("invalid coupon! ")
