# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 1
# Question Number: 1.1

while True:
    print("\n--- Number Theory Menu ---")
    print("1. Check Prime Number")
    print("2. Find GCD and LCM")
    print("3. Check Palindrome Number")
    print("4. Check Armstrong Number")
    print("5. Display Number Pattern")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter a number: "))
        if n > 1:
            for i in range(2, n):
                if n % i == 0:
                    print("Not a Prime Number")
                    break
            else:
                print("Prime Number")
        else:
            print("Not a Prime Number")

    elif choice == "2":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        x, y = a, b

        while b:
            a, b = b, a % b

        gcd = a
        lcm = abs(x * y) // gcd if gcd != 0 else 0
        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == "3":
        n = input("Enter a number: ")
        if n == n[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == "4":
        n = int(input("Enter a number: "))
        total = 0
        temp = n
        digits = len(str(abs(n)))

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if n >= 0 and total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

    elif choice == "5":
        rows = int(input("Enter number of rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == "6":
        print("Program ended.")
        break

    else:
        print("Invalid choice! Please try again.")
