
# PHYSICS OPERATIONS PROGRAM

# 1. Force
def force(mass, acceleration):
    return mass * acceleration


# 2. Tension
def tension(mass):
    gravity = 9.8
    return mass * gravity


# 3. Velocity
def velocity(distance, time):
    return distance / time


# 4. Acceleration
def acceleration(final_velocity, initial_velocity, time):
    return (final_velocity - initial_velocity) / time


# 5. Resistance
def resistance(voltage, current):
    return voltage / current


# MAIN PROGRAM
while True:

    print("\n===== PHYSICS CALCULATOR =====")
    print("1. Force")
    print("2. Tension")
    print("3. Velocity")
    print("4. Acceleration")
    print("5. Resistance")

    choice = input("\nSelect an operation (1-5): ")

    if choice == "1":
        mass = float(input("Enter mass: "))
        acc = float(input("Enter acceleration: "))
        print("Force =", force(mass, acc), "N")

    elif choice == "2":
        mass = float(input("Enter mass: "))
        print("Tension =", tension(mass), "N")

    elif choice == "3":
        distance = float(input("Enter distance: "))
        time = float(input("Enter time: "))

        if time == 0:
            print("Time cannot be zero!")
        else:
            print("Velocity =", velocity(distance, time), "m/s")

    elif choice == "4":
        final = float(input("Enter final velocity: "))
        initial = float(input("Enter initial velocity: "))
        time = float(input("Enter time: "))

        if time == 0:
            print("Time cannot be zero!")
        else:
            print("Acceleration =", acceleration(final, initial, time), "m/s^2")

    elif choice == "5":
        voltage = float(input("Enter voltage: "))
        current = float(input("Enter current: "))

        if current == 0:
            print("Current cannot be zero!")
        else:
            print("Resistance =", resistance(voltage, current), "Ohms")

    else:
        print("Invalid choice!")

    again = input("\nDo you want to continue? (yes/no): ").lower()

    if again != "yes":
        print("Physics Calculator Closed. Goodbye!")
        break
