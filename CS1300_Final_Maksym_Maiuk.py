# Problem 1

for number in range(1, 16):
    if number % 3 == 0:
        print("Fizz")
    else:
        print(number)


# Problem 2 Creating an additional table

n = 5

for i in range(1, 11):
    print(f"{n} + {i} = {n + i}")


# Problem 3 Sum a list


def sum_list(lst):
    total = 0
    for number in lst:
        total += number
    return total


print(sum_list([1, 2, 3, 4]))  # 10
print(sum_list([5]))  # 5
print(sum_list([2, -2, 7]))  # 7
print(sum_list([]))  # 0


# Problem 4 List of Even Numbers


def evens(n):
    numbers = []
    for i in range(1, n + 1):
        numbers.append(i * 2)
    return numbers


print(evens(1))
print(evens(3))
print(evens(5))
print(evens(0))


# Problem 5  Water Consumed Tracker
total = 0.0

while True:
    print("1. Show total")
    print("2. Add water")
    print("3. Quit")

    choice = input("Enter choice: ")

    if choice == "1":
        print(f"Total water: {total:.1f} oz.")

    elif choice == "2":
        amount = float(input("Enter ounces: "))

        if amount > 0:
            total += amount
            print("Water added.")
        else:
            print("Amount must be positive.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please select a number 1-3.")
