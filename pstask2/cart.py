# You are building a cart page for your website. The website sells (10 marks)
# Mug - M - 500 INR Per piece
# Jeans - J - 3000 INR Per piece
# T shirt - T - 1500 INR Per piece
# Pen - P - 10 INR Per piece

# You need to calculate the total price of the cart based on the sample Input and output as items
# are added on the cart
# Sample Input [“M 3”, “J 1”, “T 2”]
# Output
# 7500 INR

# Explanation
# Sample Input
# The first line indicates the number of lines of the input
# The next time indicates the items and space with price
# M is Mug, J is Jeans, T is for T shirt, P is for Pen
# Sample Output
# 3 Mugs is 1500
# 1 Jeans is 3000
# 2 Tshirt is 3000



def cart(arr):

    total = 0

    for i in range(len(arr)):

        name = arr[i].split()[0]
        qty = int(arr[i].split()[1])

        if name == "M":
            total = total + qty * 500

        elif name == "J":
            total = total + qty * 3000

        elif name == "T":
            total = total + qty * 1500

        elif name == "P":
            total = total + qty * 10

    return total


result = cart(["M 6", "J 3", "T 7"])
print("Total Price:", result, "INR")