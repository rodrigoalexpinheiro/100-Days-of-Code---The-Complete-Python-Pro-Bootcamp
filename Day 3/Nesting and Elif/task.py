from collections.abc import tuple_iterator

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
total_bill = 0

if height >= 120:
   print("You can ride the rollercoaster")
   age = int(input("What is your age? "))
   if age <= 12:
       total_bill = 5
       print("Your price is  5 USD")
   elif age <= 18:
       total_bill = 7
       print("Your price is 7 USD")
   else:
       total_bill = 12
       print("Your price is 12 USD")

   photo = input("Would you like to add photo for extra 3 USD?  y for Yes and n for No: ")
   if photo == "y":
       print("You have added photo for extra 3 USD")
       total_bill += 3

   print(f"Your total price is USD {total_bill}")  #PAY ATTENTION INDENTATION, has to put right place otherwise final value will be wrong

else:
   print("Sorry you have to grow taller before you can ride.")


# price = int(input("How much do you pay? "))
# if age =\> 18:
#     print ("You have to pay full price = 18 USD")
# else:
#     print ("You have to pay half price = 9 USD")