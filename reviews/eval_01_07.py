# EVAL · Lessons 01 to 07
# 10 functions, from easy to hard. Replace each "pass" with your code.
# Run the file whenever you want: the score at the bottom updates by itself.
# Don't edit the TESTS section.


# 1. LESSON 01 · Return the minutes as text, like "2h 15m".
#    minutes_to_text(135) -> "2h 15m"
def minutes_to_text(total_minutes):
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours}h {minutes}m"

# 1.5 · Return the hours as text, like "1d 2h" (days and hours).
#       A day has 24 hours.
def hours_to_text(total_hours):
    days = total_hours // 24
    hours = total_hours % 24
    return f"{days}d {hours}h"
'''
print(hours_to_text(26))   # should be: 1d 2h
print(hours_to_text(24))   # should be: 1d 0h
print(hours_to_text(5))    # should be: 0d 5h
'''

# 2. LESSON 02 · Return True if the year is a leap year, False if not.
#    Divisible by 4 and not by 100, OR divisible by 400.
def is_leap(year):
    return year % 4 == 0 and year % 100 != 0 or year % 400 == 0

# 2.5 · Return True if the number is divisible by 3 and NOT by 5,
#       OR if it's divisible by 7. Otherwise False.
def is_special(number):
    return number % 3 == 0 and number % 5 !=0 or number % 7 == 0
'''
print(is_special(9))    # should be: True
print(is_special(15))   # should be: False
print(is_special(14))   # should be: True
print(is_special(10))   # should be: False
'''

# 3. LESSON 02 · Return the shipping cost:
#    0 if the customer is premium OR the total is OVER 100,
#    5 if the total is 50 or more, otherwise 10.
def shipping_cost(total, is_premium):
    if is_premium or total > 100:
        return 0 
    elif total >= 50:
        return 5
    else: 
        return 10
'''
print(shipping_cost(120, False))   # should be: 0
print(shipping_cost(100, False))   # should be: 5
print(shipping_cost(40, True))     # should be: 0
print(shipping_cost(50, False))    # should be: 5
print(shipping_cost(49, False))    # should be: 10
'''

# 4. LESSON 03 · Return a NEW list with the numbers that are
#    greater than the average of the list. Same order.
#    above_average([2, 4, 6, 8]) -> [6, 8]
def above_average(numbers):
    total = 0
    for number in numbers:
        total = number + total
    average = total / len(numbers)

    new_list = []
    for number in numbers:
        if number > average:
            new_list.append(number)
    return new_list

print(above_average([2, 4, 6, 8])) # should be: [6, 8]
print(above_average([5, 5, 5]))     # should be: []
print(above_average([1, 10]))

#print(above_average([2, 4, 6, 8]))   # should be: [6, 8]
#print(above_average([5, 5, 5]))      # should be: []
#print(above_average([1, 10]))        # should be: [10]


# 5. LESSON 04 · Clean a username: no spaces at the ends,
#    all lower case, and the spaces in the middle replaced by "_".
#    clean_username("  Juan Carlos ") -> "juan_carlos"
def clean_username(raw):
    pass


# 6. LESSON 05 · Return a dictionary with how many times each LETTER appears.
#    Ignore upper/lower case, and don't count spaces.
#    count_letters("Aba b") -> {"a": 2, "b": 2}
def count_letters(text):
    pass


# 7. LESSON 05 · Receive a list of accounts (dictionaries with "name" and "balance")
#    and return the NAME of the account with the highest balance.
def richest(accounts):
    pass


# 8. LESSONS 04 + 07 · The amounts come in one text separated by commas.
#    Return the sum of the ones that are whole numbers, skipping the rest.
#    Watch out for the spaces.
#    sum_valid("10, 20, x, 30") -> 60
def sum_valid(text):
    pass


# 9. LESSONS 05 + 07 · Move money between two accounts in a dictionary.
#    - If either name is not in the dictionary -> raise ValueError("unknown account")
#    - If the amount is 0 or less              -> raise ValueError("invalid amount")
#    - If the sender doesn't have enough       -> raise ValueError("insufficient funds")
#    - Otherwise, take it from one, add it to the other, and return the dictionary.
def transfer(accounts, sender, receiver, amount):
    pass


# 10. EVERYTHING · Receive a list of orders (dictionaries with "item" and "qty").
#     The quantity comes as TEXT. Return a dictionary with the total quantity
#     per item, skipping the orders whose quantity isn't a whole number.
def total_per_item(orders):
    pass


# =========================================================
# TESTS · don't edit below this line
# =========================================================
score = 0
total_tests = 0

def check(label, test):
    global score, total_tests
    total_tests = total_tests + 1
    try:
        passed = test()
    except Exception as error:
        passed = False
        label = f"{label}  ({type(error).__name__})"
    if passed:
        score = score + 1
    print("✅" if passed else "❌", label)

def raises(function, message):
    try:
        function()
    except ValueError as error:
        return str(error) == message
    return False
'''
check("1. 135 minutes", lambda: minutes_to_text(135) == "2h 15m")
check("1. 60 minutes", lambda: minutes_to_text(60) == "1h 0m")
check("1. 59 minutes", lambda: minutes_to_text(59) == "0h 59m")


check("2. 2024", lambda: is_leap(2024) == True)
check("2. 1900", lambda: is_leap(1900) == False)
check("2. 2000", lambda: is_leap(2000) == True)
check("2. 2023", lambda: is_leap(2023) == False)

check("3. 120, not premium", lambda: shipping_cost(120, False) == 0)
check("3. 100, not premium", lambda: shipping_cost(100, False) == 5)
check("3. 40, premium", lambda: shipping_cost(40, True) == 0)
check("3. 50, not premium", lambda: shipping_cost(50, False) == 5)
check("3. 49, not premium", lambda: shipping_cost(49, False) == 10)

check("4. [2, 4, 6, 8]", lambda: above_average([2, 4, 6, 8]) == [6, 8])
check("4. [5, 5, 5]", lambda: above_average([5, 5, 5]) == [])

check("5. '  Juan Carlos '", lambda: clean_username("  Juan Carlos ") == "juan_carlos")
check("5. 'ANA'", lambda: clean_username("ANA") == "ana")

check("6. 'Aba b'", lambda: count_letters("Aba b") == {"a": 2, "b": 2})
check("6. 'Hi hi'", lambda: count_letters("Hi hi") == {"h": 2, "i": 2})

people = [
    {"name": "Ana", "balance": 300},
    {"name": "Luis", "balance": 900},
    {"name": "Marta", "balance": 500},
]
check("7. Luis", lambda: richest(people) == "Luis")

check("8. '10, 20, x, 30'", lambda: sum_valid("10, 20, x, 30") == 60)
check("8. 'a, b'", lambda: sum_valid("a, b") == 0)

bank = {"Ana": 100, "Luis": 50}
check("9. normal", lambda: transfer(bank, "Ana", "Luis", 30) == {"Ana": 70, "Luis": 80})
check("9. unknown", lambda: raises(lambda: transfer(bank, "Ana", "Pedro", 10), "unknown account"))
check("9. invalid", lambda: raises(lambda: transfer(bank, "Ana", "Luis", 0), "invalid amount"))
check("9. insufficient", lambda: raises(lambda: transfer(bank, "Luis", "Ana", 500), "insufficient funds"))

orders = [
    {"item": "coffee", "qty": "2"},
    {"item": "tea", "qty": "three"},
    {"item": "coffee", "qty": "1"},
    {"item": "juice", "qty": "4"},
]
check("10. totals", lambda: total_per_item(orders) == {"coffee": 3, "juice": 4})

print()
print(f"SCORE: {score} / {total_tests}")
'''