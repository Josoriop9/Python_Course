# Lesson 07 · Errors and exceptions
# Run this file and read it top to bottom.


# =========================================================
# 1. READING AN ERROR (traceback)
# =========================================================
# When something breaks, Python prints a TRACEBACK. Read it BOTTOM-UP:
#
#   Traceback (most recent call last):
#     File "exercises.py", line 12, in <module>     <- WHERE: file and line
#       total = price + 5                           <- the line that failed
#   TypeError: can only concatenate str (not "int") to str
#   ^^^^^^^^^  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#   TYPE       MESSAGE: what went wrong
#
# 1. Last line: the error type and the message.
# 2. Line above it: the code that failed.
# 3. "line 12": where to look in your file.

# The most common ones (remove the # to see each one):
# int("hello")          # ValueError        -> right type, wrong value
# "5" + 5               # TypeError         -> mixing types that don't mix
# {"a": 1}["b"]         # KeyError          -> that dictionary key doesn't exist
# [1, 2][5]             # IndexError        -> that list position doesn't exist
# print(totl)           # NameError         -> that variable doesn't exist (typo?)
# 10 / 0                # ZeroDivisionError -> dividing by zero
# "abc".push("d")       # AttributeError    -> that type doesn't have that method
# if x > 3              # SyntaxError       -> Python can't even read it (missing :)


# =========================================================
# 2. TRY / EXCEPT: try it, and if it fails, do something else
# =========================================================
text = "hello"
try:
    number = int(text)        # this might fail
    print(number)
except:
    print("That's not a number")   # runs ONLY if the try failed

# Without try, the program would crash. With try, it keeps going.
print("The program is still running")


# =========================================================
# 3. CATCH SPECIFIC ERRORS
# =========================================================
# A bare "except:" catches EVERYTHING, even your own typos. Be specific.
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "can't divide by zero"
    except TypeError:
        return "numbers only"

print(safe_divide(10, 2))     # 5.0
print(safe_divide(10, 0))     # can't divide by zero
print(safe_divide(10, "x"))   # numbers only

# You can also read the error message:
try:
    int("abc")
except ValueError as error:
    print("Problem:", error)  # Problem: invalid literal for int() with base 10: 'abc'


# =========================================================
# 4. ELSE AND FINALLY
# =========================================================
# else    -> runs ONLY if the try did NOT fail
# finally -> runs ALWAYS, failed or not (closing files, logging...)
prices = {"coffee": 3.5}
item = "coffee"
try:
    price = prices[item]
except KeyError:
    print(f"{item} not found")
else:
    print(f"{item} costs {price}")    # only if the key existed
finally:
    print("Lookup done")              # always

# Keep the try SMALL: only the line that can fail goes inside.
# What depends on it goes in else.


# =========================================================
# 5. ASK UNTIL THE INPUT IS VALID (the CS50P classic)
# =========================================================
# while True repeats forever... until a break gets you out.
# Remove the ''' marks to try it.
'''
while True:
    try:
        age = int(input("Age: "))
        break                      # it worked: leave the loop
    except ValueError:
        print("That's not a number, try again")
print(f"Your age is {age}")
'''


# =========================================================
# 6. RAISE: throw your own error
# =========================================================
# When something makes no sense, stop and say why.
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount

print(withdraw(100, 30))           # 70

try:
    withdraw(100, 500)
except ValueError as error:
    print("Error:", error)         # Error: insufficient funds


# =========================================================
# REMEMBER
# =========================================================
# - Read tracebacks bottom-up: error type, message, line.
# - try what can fail; except handles it so the program doesn't crash.
# - Catch SPECIFIC errors (ValueError, KeyError...), not a bare except.
# - else = only if it worked. finally = always.
# - while True + try + break = ask until the input is valid.
# - raise ValueError("why") when the data makes no sense.
