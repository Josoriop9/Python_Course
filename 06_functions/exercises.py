'''
# 1. Define a function called show_menu that prints these three lines:
#    "1. Coffee"
#    "2. Tea"
#    "3. Juice"
def show_menu():
    print("1. Coffee")
    print("2. Tea")
    print("3. Juice")

# 2. Call show_menu twice.
show_menu()
show_menu()

# 3. Break something on purpose: call it WITHOUT parentheses (show_menu)
#    and run it. What happens? Then put the parentheses back.

show_menu
'''


'''
# 1. Define a function called show_price that receives a price
#    and prints: "The price is $X"   (X is the price)
def show_price(price):
    print(f"The price is ${price}")

# 2. Call it with 50, then with 120.
show_price(50)
show_price(120) 

# 3. Define a function called check_age that receives an age
#    and prints "adult" if it's 18 or more, otherwise "minor".
def check_age(age):
    if age >= 18:
        print("adult")
    else:
        print("minor")
# 4. Call it with 25, then with 15, then with 18.
check_age(25)
check_age(15)
check_age(18)
'''

'''
# 1. A function called add_tax that receives a price
#    and RETURNS the price plus 10%.
#    (no print inside the function)
def add_tax(price):
    return price * 0.1 + price

# 2. Use it: store add_tax(100) in total, then print total.
total = add_tax(100)
print(total)
total = add_tax(50)
print(total)

# 3. Change check_age so it RETURNS "adult" or "minor" instead of printing.
#    Then store check_age(25) in group and print group.
def check_age(age):
    if age >= 18:
        return "adult"
    else:
        return "minor"

group = check_age(25)
print(group)
group = check_age(15)
print(group)

# --- Tests ---
print("1. add_tax(100):", add_tax(100) == 110)
print("1. add_tax(50):", add_tax(50) == 55)
print("3. check_age(25):", check_age(25) == "adult")
print("3. check_age(15):", check_age(15) == "minor")
'''
'''
# 1. A function called rectangle_area that receives width and height
#    and RETURNS the area (width times height).
def rectangle_area(width, height):
    return width * height

# 2. A function called greet that receives a name and a greeting,
#    with "Hello" as the default greeting, and RETURNS "<greeting>, <name>!"
#    Example: greet("Ana") -> "Hello, Ana!"
#             greet("Ana", "Hola") -> "Hola, Ana!"
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# 3. A function called final_price that receives a price and a discount,
#    with 0 as the default discount (it's a percentage, like 10 for 10%),
#    and RETURNS the price after the discount.
#    Example: final_price(200, 10) -> 180.0
def final_price(price, discount=0):
    money_off = price * discount / 100
    return price - money_off

# --- Tests ---
print("1. area:", rectangle_area(4, 5) == 20)
print("2. greet default:", greet("Ana") == "Hello, Ana!")
print("2. greet custom:", greet("Ana", "Hola") == "Hola, Ana!")
print("3. no discount:", final_price(200) == 200)
print("3. 10% off:", final_price(200, 10) == 180)
print("3. named:", final_price(discount=25, price=80) == 60)
'''

'''
# Lesson 06 · Topic 5: your patterns inside functions
# Replace each "pass" with your code. Each function must RETURN its result.
# You don't call the functions: the tests at the bottom call them for you.


# 1. COUNTER: return how many vowels the text has, ignoring upper/lower case.
def count_vowels(text):
    contador = 0
    for letter in text:
        if letter.lower() in "aeiou":
            contador = contador + 1
    return contador


# 2. DECISIONS: return "review" if the amount is OVER 10000,
#    "high" if it's OVER 1000, otherwise "normal".
def classify(amount):
    if amount > 10000:
        return "review"
    elif amount > 1000:
        return "high"
    else:
        return "normal"


# 3. COUNT BY KEY: receive a list and return a dictionary
#    with how many times each item appears.
def count_frequencies(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts
    
# 4. CHALLENGE: receive a list of complaints and return the percentage
#    of complaints that contain "didn't make" (ignoring upper/lower case).
def fraud_percentage(complaints):
    frauds = 0
    for complaint in complaints:
        if "didn't make" in complaint.lower():
            frauds = frauds + 1
    percentage = frauds / len(complaints) * 100
    return percentage



# --- Tests ---
print("1. count_vowels:", count_vowels("Colombia") == 4)
print("1. count_vowels caps:", count_vowels("AEIOU") == 5)
print("2. classify 7000:", classify(7000) == "high")
print("2. classify 10000:", classify(10000) == "high")
print("2. classify 15000:", classify(15000) == "review")
print("2. classify 500:", classify(500) == "normal")
print("3. count_frequencies:", count_frequencies(["a", "b", "a"]) == {"a": 2, "b": 1})

complaints = [
    "They charged me twice",
    "The app won't open",
    "There's a purchase I didn't make",
    "they CHARGED me twice again",
    "I want to change my address",
]
print("4. fraud_percentage:", fraud_percentage(complaints) == 20.0)
'''