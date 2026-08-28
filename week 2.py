#This week 2 assignment is to create a simple program that calculates the total cost of an item based on its price and quantity. The program will prompt the user to input the price and quantity, then it will calculate and display the total cost.
price =float(input("Enter the price of the item: ")) #input the price of the item 
quantity =int(input("Enter the quantity of the item: ")) #input the quantity of the item

total = price * quantity
print(f"The total cost of the item is {total}")