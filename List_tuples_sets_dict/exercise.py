#Create a list of 5 fruits.
#Change the 2nd fruit
#Add a new fruit at the end
#Remove the first fruit
#Sort the list alphabetically

fruits = ["Orange","banana","Kiwi","Apple","Grapes"]
fruits[1] = "Strawberry"
print(fruits)

fruits.append("Mango")
fruits.sort()
print(fruits)


#Create a tuple of 4 numbers
#Try to change the 3rd number(see what happens)
number = (2,4,5,6)
number[2] = 0
print(number)

#Create a set of 5 numbers, including duplicates.
#Add a new number
#Remove a number
#Print the set

num = {1,3,4,1,6,7}
num.add(3)
num.remove(1)
print(num)