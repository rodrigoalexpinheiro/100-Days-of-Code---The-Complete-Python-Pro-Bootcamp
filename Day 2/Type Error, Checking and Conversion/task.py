#len("12345")

#PAUSE 2. Write out 4 type checks to print all 4 data types
#print(type(True))
#print(type("True"))
#print(type(123))
#print(type(853.58))


#PAUSE 3. Make this line of code run without errors

# print("Number of letters in your name: " + len(input("Enter your name")))

username = input("Enter your username: ")
length_username = len(username)

print(type("letters in name")) #string, it will appear below as text
print(type(length_username)) # this is integer, it will count how many letters and show in below output

print("letters in name: " + str(length_username)) #This will print 2 lines above in sequence, space to separate them

