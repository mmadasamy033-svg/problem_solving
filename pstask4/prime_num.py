def check_prime(n):
    if n <= 1:
        print(n, "is not a prime number")
        return

    c = 0

    for i in range(1, n + 1):
        if n % i == 0:
            c = c + 1

    if c == 2:
        print(n, "is a prime number")
    else:
        print(n, "is not a prime number")


num = int(input("Enter a number: "))
check_prime(num)