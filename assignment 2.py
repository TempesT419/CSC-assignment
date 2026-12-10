
# Assignment 2
# Python Functions and Physics Calculator

# Function 1: Find the sum of numbers in a list
def find_sum(numbers):
    total = 0

    for number in numbers:
        total += number

    return total


# Function 2: Find the average of numbers in a list
def find_average(numbers):
    if len(numbers) == 0:
        return 0

    total = find_sum(numbers)
    average = total / len(numbers)

    return average


# Function 3: Calculate force
def calculate_force(mass, acceleration):
    return mass * acceleration


# Main program
print("WELCOME TO MY PYTHON CALCULATOR")

while True:
    print("\nChoose an operation:")
    print("1. Find the sum of numbers")
    print("2. Find the average")
    print("3. Calculate force")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        numbers = [10, 20, 30, 40]
        print("Numbers:", numbers)
        print("Sum:", find_sum(numbers))

    elif choice == "2":
        numbers = [10, 20, 30, 40]
        print("Numbers:", numbers)
        print("Average:", find_average(numbers))

    elif choice == "3":
        mass = float(input("Enter mass in kg: "))
        acceleration = float(input("Enter acceleration in m/s²: "))

        result = calculate_force(mass, acceleration)
        print("Force:", result, "N")

    else:
        print("Invalid choice. Try again.")

    again = input("\nWould you like to perform another operation? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using my calculator!")
        break
