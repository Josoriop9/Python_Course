# Lesson 07 · Exercises: errors and exceptions
# One topic at a time. When you finish a topic, wrap it in ''' like before.
# You don't call the functions: the tests call them for you.


# =========================================================
# TOPIC 1 · Reading errors
# =========================================================
# Without running anything, write the NAME of the error each line would raise.
# Store it as text, for example: answer_1 = "KeyError"

'''
# int("hello")
answer_1 = "ValueError"

# [10, 20, 30][3]
answer_2 = "IndexError"

# {"name": "Ana"}["age"]
answer_3 = "KeyError"

# 100 / 0
answer_4 = "ZeroDivisionError"

# "Total: " + 50
answer_5 = "TypeError"

# print(totla)      (the variable is called total)
answer_6 = "NameError"
'''



'''
# =========================================================
# TOPIC 2 · try / except
# =========================================================

# 1. A function called safe_int that receives a text.
#    It returns the text converted to int, or None if it can't be converted.

def safe_int(text):
    try:
        number = int(text)
        return number
    except:
        return None
        
# 2. A function called safe_get that receives a list and a position.
#    It returns the item at that position, or "no item" if the position doesn't exist.

def safe_get(items, position):
    try:
        return items[position]
    except:
        return "no item"


# --- Tests ---
print("2.1 number:", safe_int("42") == 42)
print("2.1 word:", safe_int("hello") is None)
print("2.1 decimal:", safe_int("4.5") is None)
print("2.2 exists:", safe_get(["a", "b", "c"], 1) == "b")
print("2.2 missing:", safe_get(["a", "b", "c"], 10) == "no item")
'''

# =========================================================
# TOPIC 3 · Catch specific errors
# =========================================================

# A function called get_price that receives a dictionary of prices,
# an item name and a quantity. It returns price times quantity.
#   - If the item is not in the dictionary -> return "unknown item"
#   - If the quantity is not a number      -> return "invalid quantity"
# Use a specific except for each error. No bare except.

'''
prices = {"coffee": 3, "tea": 2}

def get_price(prices, item, quantity):
    try:
        return prices[item] * int(quantity)
    except KeyError:
        return "unknown item"
    except ValueError :
        return "invalid quantity"


# --- Tests ---
print("3. normal:", get_price(prices, "coffee", 2) == 6)
print("3. normal:", get_price(prices, "tea", 8) == 16)
print("3. unknown:", get_price(prices, "juice", 2) == "unknown item")
print("3. invalid:", get_price(prices, "tea", "two") == "invalid quantity")
'''


'''
# =========================================================
# TOPIC 4 · else and finally
# =========================================================

prices = {"coffee": 3, "tea": 2}
log = []

# A function called find_price that receives the prices and an item.
#   - try: get the price from the dictionary (only that line inside the try)
#   - except KeyError: return "not found"
#   - else: return "<item>: $<price>"   for example "coffee: $3"
#   - finally: append the item to log (so every search is recorded)
def find_price(prices, item):
    try:
        price = prices[item]
    except KeyError:
        return "not found"
    else:
        return f"{item}: ${price}"
    finally:
        log.append(item)

# --- Tests ---
print("4. found:", find_price(prices, "coffee") == "coffee: $3")
print("4. not found:", find_price(prices, "juice") == "not found")
print("4. log:", log == ["coffee", "juice"])
'''

'''
# =========================================================
# TOPIC 5 · Ask until the input is valid
# =========================================================

# Ask the user for a quantity of coffees.
#   - If they type something that is not a whole number, print
#     "Please type a number" and ask again.
#   - When it works, leave the loop and print
#     "Total: $<quantity * 3>"
#
# Try it typing: "two", then "2.5", then "4"  ->  it should print "Total: $12"

while True: 
    try: 
        coffees = int(input("coffees: "))
        break
    except ValueError:
        print("Please type a number")

Total = coffees * 3
print(f"Total: ${Total}")
'''

# =========================================================
# TOPIC 6 · raise
# =========================================================

# A function called withdraw that receives a balance and an amount.
#   - If the amount is 0 or less   -> raise ValueError("amount must be positive")
#   - If the amount is over the balance -> raise ValueError("insufficient funds")
#   - Otherwise return the new balance.

'''
def withdraw(balance, amount):
    if amount <= 0:
         raise ValueError("amount must be positive")
    elif amount > balance: 
         raise ValueError("insufficient funds")
    else: 
        return balance - amount

# --- Tests ---
print("6. normal:", withdraw(100, 30) == 70)
print("6. exact:", withdraw(100, 100) == 0)

try:
    withdraw(100, 500)
    print("6. too much: False")
except ValueError as error:
    print("6. too much:", str(error) == "insufficient funds")

try:
    withdraw(100, -5)
    print("6. negative: False")
except ValueError as error:
    print("6. negative:", str(error) == "amount must be positive")
'''