#Simple Calculator program
print("Welcome to Simple Calculator")

#get two numbers from user
num_1= int(input("enter the first number:"))
num_2= int(input("enter the second number:"))

#choose the operation to perform
print("\n choose the operation to perform:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

#get the user's choice
choice= int(input("enter your choice(1-4):"))


#performs addition
if choice==1:
    result= num_1 + num_2
    print("the sum of two numbers is:",result)


#performs subtraction
elif choice==2:
    result= num_1 - num_2
    print("the difference of two numbers is:",result)

#performs multiplication
elif choice==3:
    result= num_1 * num_2
    print("the product of two numbers is:",result)

#performs division and handles division by zero error  
elif choice==4:
    try:
        result= num_1 / num_2
        print("The division of the two numbers is:",result)
    except ZeroDivisionError:
        print("Error: Division by zero is not possible.")
        
#handles invalid choice       
else:
    print("Invalid choice, Please select a number between 1 to 4")        


