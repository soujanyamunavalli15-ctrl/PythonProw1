def check_even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


def check_prime(n):
    if n < 2:
        return False

    i = 2
    while i < n:
        if n % i == 0:
            return False
        i += 1

    return True


num = int(input("Enter a number: "))

print("Number is:", check_even_odd(num))

if check_prime(num):
    print("Number is Prime")
else:
    print("Number is Not Prime")
