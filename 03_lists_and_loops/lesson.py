# Lesson 03 · Lists and loops
# Run this file and read it top to bottom.


# =========================================================
# 1. LISTS: many values, in order, in one box
# =========================================================
savings = [4600, 5200, 3900, 4800]
names = ["Ana", "Luis", "Marta"]
mixed = [32, "hello", True, 4.5]    # a list can mix types
empty = []                          # an empty list
print(savings)
print(len(savings))   # 4 -> how many items


# =========================================================
# 2. POSITIONS (indexes): they start at 0
# =========================================================
#            index:  0     1     2     3
# savings =       [4600, 5200, 3900, 4800]
#  negative index:  -4    -3    -2    -1
print(savings[0])    # 4600 -> the first
print(savings[1])    # 5200 -> the second
print(savings[-1])   # 4800 -> the last
print(savings[-2])   # 3900 -> second to last
# print(savings[10])   # IndexError: that position doesn't exist


# =========================================================
# 3. SLICES: a piece of the list [start:end] (end NOT included)
# =========================================================
print(savings[0:2])   # [4600, 5200]
print(savings[1:])    # [5200, 3900, 4800] -> from 1 to the end
print(savings[:2])    # [4600, 5200]       -> from the start to 2
print(savings[::-1])  # [4800, 3900, 5200, 4600] -> reversed


# =========================================================
# 4. CHANGING A LIST
# =========================================================
fruits = ["mango", "pear"]

fruits.append("apple")       # adds to the END
print(fruits)                # ['mango', 'pear', 'apple']

fruits.insert(0, "banana")   # adds at a POSITION
print(fruits)                # ['banana', 'mango', 'pear', 'apple']

fruits[1] = "kiwi"           # REPLACES the item at a position
print(fruits)                # ['banana', 'kiwi', 'pear', 'apple']

fruits.remove("pear")        # removes by VALUE (the first match)
print(fruits)                # ['banana', 'kiwi', 'apple']

last = fruits.pop()          # removes the LAST one and hands it back
print(last, fruits)          # apple ['banana', 'kiwi']

# append, insert, remove and pop change the list directly. No = needed.
# fruits = fruits.append("x")  -> WRONG: append returns None, list is lost.


# =========================================================
# 5. ASKING A LIST QUESTIONS
# =========================================================
numbers = [3, 8, 1, 9, 4, 8]
print(8 in numbers)          # True  -> is it inside?
print(7 not in numbers)      # True  -> is it NOT inside?
print(numbers.count(8))      # 2     -> how many times it appears
print(numbers.index(9))      # 3     -> position of the first 9

# Built-in shortcuts (you'll practice WITHOUT them first, to learn the logic):
print(sum(numbers), min(numbers), max(numbers))   # 33 1 9


# =========================================================
# 6. SORTING
# =========================================================
print(sorted(numbers))       # [1, 3, 4, 8, 8, 9] -> NEW list, original unchanged
print(numbers)               # [3, 8, 1, 9, 4, 8]
numbers.sort()               # changes the original list
print(numbers)               # [1, 3, 4, 8, 8, 9]
numbers.sort(reverse=True)   # biggest first
print(numbers)               # [9, 8, 8, 4, 3, 1]


# =========================================================
# 7. FOR: go through a list one by one
# =========================================================
for name in names:
    print(f"Hello, {name}")
# "name" is a box you invent. Each turn it holds the next item.
# Use singular for the item, plural for the list: for name in names.


# =========================================================
# 8. RANGE: repeat with numbers (end NOT included)
# =========================================================
for month in range(1, 4):
    print(month)             # 1, 2, 3
for month in range(2, 13, 2):
    print(month)             # 2, 4, 6, 8, 10, 12 -> third number is the step

# When you need the position AND the value:
for position, name in enumerate(names):
    print(position, name)    # 0 Ana, 1 Luis, 2 Marta


# =========================================================
# 9. THE FOUR PATTERNS
# =========================================================
transactions = [1200, 450, 1000, 3200, 80, 1000]

# ACCUMULATOR -> "how much in total?" Starts at 0, adds the VALUE.
total = 0
for transaction in transactions:
    total = total + transaction
print(total)        # 6930

# COUNTER -> "how many meet a condition?" Starts at 0, adds 1 inside an if.
over_1000 = 0
for transaction in transactions:
    if transaction > 1000:
        over_1000 = over_1000 + 1
print(over_1000)    # 2

# CHAMPION -> "the biggest / smallest?" Starts with the FIRST item,
# and replaces it every time a better one shows up.
smallest = transactions[0]
for transaction in transactions:
    if transaction < smallest:
        smallest = transaction
print(smallest)     # 80
# Why not start at 0? Nothing is smaller than 0, so you'd get 0,
# which isn't even in the list.

# FILTER -> "which ones meet a condition?" Starts with [], appends inside an if.
big_ones = []
for transaction in transactions:
    if transaction > 1000:
        big_ones.append(transaction)
print(big_ones)     # [1200, 3200]

# Average = total / how many there are (not / 2!)
average = round(total / len(transactions), 1)
print(average)      # 1155.0


# =========================================================
# 10. WHILE: repeat WHILE something is true
# =========================================================
# for  -> goes through a list that already exists (you know how many turns).
# while -> repeats until a condition becomes false (you don't know how many).
savings_now = 94000
months = 0
while savings_now < 150000:
    savings_now = savings_now + 4600
    months = months + 1
print(months)       # 13

# If the condition never becomes false, it never stops: press Ctrl + C.


# =========================================================
# 11. INSIDE OR OUTSIDE THE LOOP?
# =========================================================
# Indented -> runs every turn.  Not indented -> runs once, after the loop.
total = 0
for transaction in [10, 20, 30]:
    total = total + transaction
    print("inside:", total)    # 10, 30, 60
print("outside:", total)       # 60


# =========================================================
# 12. BREAK SOMETHING ON PURPOSE (remove the # to see the error)
# =========================================================
# print(savings[10])        # IndexError: position doesn't exist
# fruits.remove("grape")    # ValueError: that value isn't in the list


# =========================================================
# REMEMBER
# =========================================================
# - Positions start at 0. [-1] is the last one.
# - append adds to the end and needs no =.
# - Four patterns: accumulator (0, + value), counter (0, + 1 in an if),
#   champion (list[0], replace), filter ([], append in an if).
# - for item in items: singular for the item, plural for the list.
# - for when you have a list, while when you don't know how many turns.
# - print inside the loop = every turn; outside = once at the end.
