# Lesson 01 · Python basics
# Run this file and read it top to bottom.


# =========================================================
# 1. VARIABLES: a box with a name
# =========================================================
# = means "store this here", NOT "is equal to".
# Python first calculates the right side, then stores the result.
age = 32
age = age + 1      # takes 32, adds 1, stores 33 back in age
print(age)         # 33


# =========================================================
# 2. TYPES: every value has one
# =========================================================
whole = 10          # int   -> whole numbers
decimal = 49.9      # float -> numbers with decimals
text = "hello"      # str   -> text, always in quotes
active = True       # bool  -> True or False (no quotes!)
print(type(decimal))   # <class 'float'>

# "True" with quotes is TEXT. True without quotes is a BOOLEAN.
print("True" == True)  # False: they are different things


# =========================================================
# 3. OPERATORS
# =========================================================
print(10 + 3)    # 13
print(10 - 3)    # 7
print(10 * 3)    # 30
print(10 / 3)    # 3.333... normal division, always a float
print(10 // 3)   # 3   how many TIMES it fits
print(10 % 3)    # 1   what is LEFT OVER
print(2 ** 3)    # 8   power

# // and % always go together. Think of candies in bags:
# 7 candies in bags of 3 -> 2 full bags (7 // 3) and 1 loose candy (7 % 3).
candies = 7
print(candies // 3, candies % 3)   # 2 1

# Classic use: split a total into units
seconds_total = 3725
hours = seconds_total // 3600             # 1 hour (3600 seconds each)
left_after_hours = seconds_total % 3600   # 125 seconds left
minutes = left_after_hours // 60          # 2 minutes
seconds = left_after_hours % 60           # 5 seconds
print(hours, minutes, seconds)            # 1 2 5
# Always ask: what UNIT am I starting from?


# =========================================================
# 4. CONVERTING TYPES
# =========================================================
# Text can't do math until you convert it.
print(int("100") + 50)      # 150   int()   -> whole numbers only
print(float("49.90") * 3)   # 149.70000000000002
print(str(32) + " years")   # "32 years"

# int("49.90") breaks: ValueError. Use float() for decimals.

# Decimals are never perfectly exact in a computer, so round them:
print(round(49.90 * 3, 2))  # 149.7   -> 2 decimals
print(round(71.964))        # 72      -> no second number = whole number
print(round(71.964, 2))     # 71.96


# =========================================================
# 5. PERCENTAGES
# =========================================================
total = 100
print(total * 0.10)          # 10.0  -> 10% of total
print(total - total * 0.10)  # 90.0  -> 10% off, way 1
print(total * 0.90)          # 90.0  -> 10% off, way 2: you pay 90%


# =========================================================
# 6. F-STRINGS: boxes inside text
# =========================================================
name = "Juan Carlos"
print(f"{name} is {age} years old")
print(f"Total: {round(49.9 * 3, 2)}")    # you can calculate inside { }
print(f"{94000:,}")                       # 94,000  -> thousands separator
print(f"{7.5:.2f}")                       # 7.50    -> always 2 decimals


# =========================================================
# 7. INPUT: asking the user
# =========================================================
# input() ALWAYS returns text. Convert it before doing math.
# Remove the # from the next two lines to try it:
# user_age = int(input("How old are you? "))
# print(f"Next year you'll be {user_age + 1}")


# =========================================================
# 8. BREAK SOMETHING ON PURPOSE (remove the # to see the error)
# =========================================================
# print("Age: " + 32)    # TypeError: can't join text and a number
# int("49.90")           # ValueError: int() only takes whole numbers


# =========================================================
# REMEMBER
# =========================================================
# - = means "store here".
# - // how many times it fits, % what is left over.
# - Check the unit you start from (seconds? minutes?).
# - Text from outside (input, files) must be converted: int() or float().
# - round(x, 2) for money.
# - Use the variable, never the number: seconds_total, not 3725.
