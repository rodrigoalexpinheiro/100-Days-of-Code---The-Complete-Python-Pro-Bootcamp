bmi = 84 / 1.65 ** 2
print(bmi)

print(int(bmi))  #always make it to the initial number, doesnt matter the digits

print(round(bmi)) #makes is round to closest full number based on the decimals

print(round (bmi, 2))  #print the 2 decimals, doesnt round up or down, just cut to 2 numbers after the dot .


score = 10
#user scores a point
score += 3
print(score)

# f-strings
print("Your score " + str(score))

#f-Strings
#In Python, we can use f-strings to insert a variable or an expression into a string.
score = 0
height = 1.8
is_winning = False

print (f"Score is = {score} , your height is {height}. Your are winning is {is_winning}")

age = 20
print("You are " + age + " years old")