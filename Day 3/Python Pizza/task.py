print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

#todo: how much pay based on pizza size
bill = 0  # starts as 0, we will be incrementing the price always using += ( it means adding to the total of 0)
if size == "S":
    bill += 15
    #print("Small pizza (S): $15")
elif size == "M":
    bill += 20
    #print("Medium pizza (M): $20")
elif size == "L":
    bill += 25
    #print("Large pizza (L): $25")
else:
    print("Please enter either 'S' or 'M' or 'L'")
#todo: how much add to bill in case pepperoni choice
if pepperoni == "Y":
    if size == "S":
       bill += 2
    else:
       bill += 3

#todo: Final amount based on whether they want extra cheese
if extra_cheese == "Y":
    bill += 1
print(f"Your final bill is: ${bill}.")