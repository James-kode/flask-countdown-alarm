print("====Welcome to Calculator App ====")
while True:
    print("\nWhat would you like to do:")
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("Enter Your choice: "))
    if choice == 5:
        print("Thank you for using calculator app")
        break
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if choice == 1:
        print(f"Output: ", num1 + num2)
    elif choice == 2:
        print (f"Output: ", num1 - num2)
    elif choice == 3:
        print(f"Output: ", num1 * num2)
    elif choice == 4:
        print(f"Output: ", num1 / num2)
    else:
        print("Invalid choice! Please select 1-5")
    print()
    
