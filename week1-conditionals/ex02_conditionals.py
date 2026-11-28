# Lesson 2 · Exercises: conditionals
# Replace each None with your code. The tests at the bottom should print True.

# 1. Classify the amount: "review" if it's over 10000,
#    "high" if it's over 1000, otherwise "normal".
amount = 12500
if amount > 10000:
    level = "review"
elif amount > 1000:
    level = "high"
else:
    level = "normal"
print(level)

# 2. Even or odd: "even" or "odd".
number = 7
if number % 2 == 0:
    parity = "even"
else:
    parity = "odd"
print(parity)

# 3. Fix the plural from ex01: "bill" if it's 1, "bills" if it's more.
price = 170000
people = 4
bill = 20000
per_person = price // people
bills = per_person // bill
left_to_pay = per_person % bill
bill_word = bills
if bill_word == 1:
    bill_word = "bill"
else:
    bill_word ="bills"
sentence = f"Each person pays {per_person}: {bills} {bill_word} and {left_to_pay} left to pay"
print(sentence)

# 4. Can travel: only if age is 18 or more AND has a visa (True or False).
age = 32
has_visa = False

if age >= 18 and has_visa:
    can_travel = True
else:
    can_travel = False

# 5. Challenge, leap year: divisible by 4, except years divisible by 100,
#    unless they're also divisible by 400 (True or False).
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(is_leap)

# --- Tests ---
print(level == "review")
print(parity == "odd")
print(sentence == "Each person pays 42500: 2 bills and 2500 left to pay")
print(can_travel == False)
print(is_leap == True)
