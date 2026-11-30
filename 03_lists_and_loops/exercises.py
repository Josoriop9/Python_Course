# Lesson 03 · Exercises: lists and loops
# Write your code under each exercise. Use as many lines as you need.
# Each answer must end up stored in the box the exercise names.

transactions = [1200, 450, 1000, 3200, 80, 1000]


# 1. ACCUMULATOR: the total, without sum(). Store it in total.

total = 0
for transaction in transactions:
    total = total + transaction

# 2. COUNTER: how many transactions are OVER 1000. Store it in over_1000.

over_1000 = 0
for transaction in transactions:
    if transaction > 1000:
        over_1000 = over_1000 + 1

# 3. CHAMPION: the smallest one, without min(). Store it in smallest.

smallest = transactions[0]
for transaction in transactions: 
    if transaction < smallest:
        smallest = transaction

# 4. The average, rounded to 1 decimal. Store it in average.
#    Hint: you already have the total.

power = len(transactions)
average = round(total / power, 1)

# 5. FILTER: a new list with only the even numbers, in the same order.
#    Store it in evens.
numbers = [3, 8, 1, 9, 4, 10]

evens = []
for number in numbers:
    if number % 2 == 0:
        evens.append(number)


# 6. WHILE: how many months until savings reach the goal.
#    Store it in months.
savings = 94000
monthly = 4600
goal = 150000
months = 0 

while savings < goal:
    savings = savings + monthly
    months = months + 1



# --- Tests (remove the # from each one when you finish that exercise) ---
print("1. total:", total == 6930)
print("2. over_1000:", over_1000 == 2)
print("3. smallest:", smallest == 80)
print("4. average:", average == 1155.0)
print("5. evens:", evens == [8, 4, 10])
print("6. months:", months == 13)
