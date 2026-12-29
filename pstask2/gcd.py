def find_gcd(a, b, c):
    if a < b and a < c :
        min = a
    elif b < a and b < c : 
        min = b
    else:
        min = c

    
    gcd = 1
    
    for i in range(1,min+1,1):
        if a % i == 0 and b % i == 0 and c % i == 0:
            gcd = i
            
    return gcd

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

result = find_gcd(num1, num2, num3)
print("GCD IS" ,result)