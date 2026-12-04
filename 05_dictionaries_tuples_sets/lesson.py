# Lesson 05 · Dictionaries, tuples and sets
# Run this file and read it top to bottom.


# =========================================================
# 1. DICTIONARIES: a card with labeled drawers
# =========================================================
# A list stores things by POSITION. A dictionary stores them by NAME (key).
#            key       value
client = {"name": "Andes Bank", "country": "CO", "employees": 10000}
print(client["name"])        # Andes Bank -> open the drawer "name"
print(len(client))           # 3 -> how many keys

# Keys are usually strings. Values can be anything: numbers, text, lists...
empty = {}                   # an empty dictionary


# =========================================================
# 2. ADD, CHANGE AND REMOVE
# =========================================================
client["sector"] = "banking"   # key didn't exist -> CREATES it
client["employees"] = 12000    # key existed -> REPLACES the value
print(client)

del client["sector"]           # removes a key
removed = client.pop("country")   # removes it and hands back the value
print(removed, client)         # CO {'name': 'Andes Bank', 'employees': 12000}


# =========================================================
# 3. KEYS THAT DON'T EXIST
# =========================================================
# print(client["phone"])                       # KeyError: no such drawer
print(client.get("phone"))                     # None -> no error
print(client.get("phone", "not registered"))   # default value if missing
print("name" in client)                        # True -> does the KEY exist?
print("phone" in client)                       # False
# in checks KEYS, not values.


# =========================================================
# 4. LOOPING THROUGH A DICTIONARY
# =========================================================
prices = {"coffee": 3.5, "bagel": 2.25, "juice": 4.0}

for item in prices:                 # loops over the KEYS
    print(item)                     # coffee, bagel, juice

for price in prices.values():       # only the VALUES
    print(price)                    # 3.5, 2.25, 4.0

for item, price in prices.items():  # KEY and VALUE together
    print(f"{item}: {price}")

print(list(prices.keys()))          # ['coffee', 'bagel', 'juice']


# =========================================================
# 5. LIST OF DICTIONARIES: how real data looks
# =========================================================
cases = [
    {"complaint": "They charged me twice", "expected": "duplicate_charge"},
    {"complaint": "The app won't open", "expected": "app_down"},
]
for case in cases:                  # each turn, case is ONE dictionary
    print(case["complaint"])        # open its drawer


# =========================================================
# 6. PATTERN: FREQUENCY COUNT (a counter per key)
# =========================================================
fruits = ["mango", "pear", "mango"]
counts = {}
for fruit in fruits:
    if fruit in counts:
        counts[fruit] = counts[fruit] + 1   # exists: add 1
    else:
        counts[fruit] = 1                   # new: create it at 1
print(counts)   # {'mango': 2, 'pear': 1}

# Same thing, shorter, with get:
counts = {}
for fruit in fruits:
    counts[fruit] = counts.get(fruit, 0) + 1
print(counts)   # {'mango': 2, 'pear': 1}

# PATTERN: TOTAL PER KEY (an accumulator per key)
orders = [("Ana", 120), ("Luis", 80), ("Ana", 50)]
totals = {}
for customer, amount in orders:
    totals[customer] = totals.get(customer, 0) + amount
print(totals)   # {'Ana': 170, 'Luis': 80}


# =========================================================
# 7. TUPLES: like a list, but can't be changed
# =========================================================
point = (4, 7)                 # parentheses instead of brackets
print(point[0], point[1])      # 4 7
# point[0] = 10                # TypeError: tuples are immutable

# Unpacking: one box per value, in one line
x, y = point
print(x, y)                    # 4 7

# Swap two variables
a, b = 1, 2
a, b = b, a
print(a, b)                    # 2 1

# Use a tuple for things that belong together and won't change:
# coordinates, (name, amount) pairs, RGB colors...


# =========================================================
# 8. SETS: no order, no duplicates
# =========================================================
visitors = ["ana", "luis", "ana", "marta", "luis"]
unique = set(visitors)
print(unique)                  # {'ana', 'luis', 'marta'} (order may vary)
print(len(unique))             # 3 -> how many different ones

tags = {"python", "ai"}        # curly braces, but no key: value
tags.add("cloud")
tags.add("python")             # already there: nothing happens
print("ai" in tags)            # True -> very fast check

# Set math
team_a = {"ana", "luis", "marta"}
team_b = {"luis", "pedro"}
print(team_a & team_b)         # {'luis'}  -> in BOTH
print(team_a | team_b)         # all of them, once each
print(team_a - team_b)         # {'ana', 'marta'} -> in A but not in B

# {} is an EMPTY DICTIONARY. An empty set is set().


# =========================================================
# 9. WHICH ONE DO I USE?
# =========================================================
# list  [ ]  -> ordered, can change, duplicates OK       (a list of transactions)
# tuple ( )  -> ordered, can't change                     (a coordinate)
# dict  {k:v}-> look things up by name                    (a client's data, counts)
# set   { }  -> unique values, fast "is it inside?"       (unique visitors)


# =========================================================
# 10. BREAK SOMETHING ON PURPOSE (remove the # to see the error)
# =========================================================
# print(client["phone"])     # KeyError: that key doesn't exist
# point[0] = 10              # TypeError: tuples can't be changed
# client("name")             # TypeError: brackets open drawers, not parentheses


# =========================================================
# REMEMBER
# =========================================================
# - dict["key"] opens a drawer. Brackets, not parentheses.
# - Assigning to a new key creates it; to an existing key replaces it.
# - .get(key, default) never breaks. in checks KEYS.
# - .items() gives key and value together in a for.
# - Frequency count: counts[x] = counts.get(x, 0) + 1
# - Tuples don't change. Sets have no duplicates: len(set(list)) = unique count.
