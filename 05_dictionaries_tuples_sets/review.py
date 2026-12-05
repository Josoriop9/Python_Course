'''
ages = {"Ana": 30, "Luis": 26, "Pedro": 40}
over_28 = 0
for name, age in ages.items():
    if age > 28:
        over_28 = over_28 + 1 
#print("over_28:", over_28 == 2)


ages = {"Ana": 30, "Luis": 26, "Pedro": 40}
max_age = 0
oldest = ""
for name, age in ages.items():
    if age > max_age:
        oldest = name
        max_age = age
print("oldest:", oldest == "Pedro")


colors = ["red", "blue", "red", "green", "blue", "red"]
counts = {}
for color in colors:
    if color in counts:
        counts[color] = counts[color] + 1
    else:
        counts[color] = 1
print(counts)   # {'red': 3, 'blue': 2, 'green': 1}
        

animals = ["cat", "dog", "cat", "bird", "cat", "dog"]
counts = {}
for animal in animals:
    if animal in counts:
        counts[animal] = counts [animal] + 1
    else:
        counts[animal] = 1
print(counts)
'''

'''
# 1. Create a dictionary called car with these keys and values:
#    "brand" -> "Toyota", "year" -> 2020, "km" -> 45000
car = {"brand": "Toyota", "year": 2020, "km": 45000}

# 2. Store the brand in brand, reading it from the dictionary.
brand = car["brand"]

# 3. Add a new key "color" with the value "red".
car["color"] = "red"

# 4. The car drove 50000 km more: update "km" using its current value.
car["km"] = car["km"] + 5000

# 5. Store how many keys the dictionary has in key_count.
key_count = len(car)

# --- Tests ---
print("2. brand:", brand == "Toyota")
print("3. color:", car["color"] == "red")
print("4. km:", car["km"] == 50000)
print("5. key_count:", key_count == 4)
'''

'''
stock = {"apples": 12, "bananas": 0, "pears": 7, "grapes": 0, "mangos": 3}

# 1. ACCUMULATOR: the total number of fruits. Store it in total.
total = 0 
for quantity in stock.values():
    total = quantity + total

# 2. COUNTER: how many fruits are out of stock (0 units). Store it in out_of_stock.
out_of_stock = 0
for fruit, quantity in stock.items():
    if quantity <= 0:
        out_of_stock = out_of_stock + 1

# 3. Print one line per fruit, like this:  "apples: 12 units"
#    (no test for this one, just check that it looks right)
for fruit, quantity in stock.items():
    print(f'{fruit}: {quantity} units')

# --- Tests ---
print("1. total:", total == 22)
print("2. out_of_stock:", out_of_stock == 2)
'''

'''
stock = {"apples": 12, "bananas": 4, "pears": 7, "grapes": 15, "mangos": 3}

# 1. The fruit with the MOST units. Store its name in most_stocked.
most_stocked = ""
quantity = 0

for fruits, stocked in stock.items():
    if stocked > quantity:
        most_stocked = fruits
        quantity = stocked

# 2. The fruit with the FEWEST units. Store its name in least_stocked.

least_stocked = ""
quantity_1 = 9999

for fruits, stocked in stock.items():
    if stocked < quantity_1:
        least_stocked = fruits
        quantity_1 = stocked

# --- Tests ---
print("1. most_stocked:", most_stocked == "grapes")
print("2. least_stocked:", least_stocked == "mangos")
'''
'''
colors = ["red", "blue", "red", "green", "blue", "red"]

# Count how many times each color appears. Store the dictionary in counts.
counts = {}
for color in colors: 
    if color in counts: 
        counts[color] = counts[color] + 1
    else:
        counts[color] = 1

# --- Tests ---
print("counts:", counts == {"red": 3, "blue": 2, "green": 1})



sentence = "to be or not to be"
# Count how many times each WORD appears. Store the dictionary in counts.
words = sentence.split()
counts = {}
for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

# --- Tests ---
print("counts:", counts == {"to": 2, "be": 2, "or": 1, "not": 1})
'''

'''
user = {"name": "Ana", "age": 30}

# 1. ONE LINE: the user's city, or "unknown" if there's no city. Store it in city.
city = user.get("city", "unknown")

# 2. ONE LINE: the user's age, or 0 if there's no age. Store it in age.
age = user.get("age", 0)

# 3. Count the votes with get, WITHOUT if / else. Store the dictionary in votes.
ballots = ["yes", "no", "yes", "yes", "abstain", "no"]
votes = {}
for ballot in ballots:
    votes[ballot] = votes.get(ballot, 0) + 1
print(votes)
# --- Tests ---
print("1. city:", city == "unknown")
print("2. age:", age == 30)
print("3. votes:", votes == {"yes": 3, "no": 2, "abstain": 1})
'''

'''
orders = ["pizza", "burger", "pizza", "salad", "pizza", "burger"]

# Count how many times each dish was ordered, using get.
# Store the dictionary in counts.
counts = {}
for order in orders:
    counts[order] = counts.get(order, 0) + 1
print(counts)
# --- Tests ---
print("counts:", counts == {"pizza": 3, "burger": 2, "salad": 1})
'''

'''
drinks = ["coffee", "tea", "coffee", "juice", "coffee", "tea", "juice"]
# Count how many times each drink was ordered.
# Use the three steps: a = get, b = a + 1, store b.
# Store the dictionary in counts.
counts = {}
for drink in drinks: 
    counts[drink] = counts.get(drink, 0) + 1
print(counts)
# --- Tests ---
#print("counts:", counts == {"coffee": 3, "tea": 2, "juice": 2})
'''

'''
orders = [
    {"customer": "Ana", "amount": 120},
    {"customer": "Luis", "amount": 80},
    {"customer": "Ana", "amount": 50},
    {"customer": "Marta", "amount": 200},
]

# 1. ACCUMULATOR: the total of all the amounts. Store it in total.
total = 0
for order in orders:
    total = total + order["amount"]

# 2. FILTER: a list with the NAMES of the customers whose order is OVER 100.
#    Store it in big_customers.
big_customers = []
for order in orders: 
    if order["amount"] > 100:
        big_customers.append(order["customer"])

# 3. TOTAL PER CUSTOMER: a dictionary with how much each customer spent.
#    Store it in per_customer.
#    Same pattern as the drinks, but instead of + 1, add the amount.
per_customer = {}
for order in orders:
    a = per_customer.get(order["customer"], 0)
    b = a + order["amount"]
    per_customer[order["customer"]] = b
print(per_customer)


# --- Tests ---
print("1. total:", total == 450)
#print("2. big_customers:", big_customers == ["Ana", "Marta"])
#print("3. per_customer:", per_customer == {"Ana": 170, "Luis": 80, "Marta": 200})
'''

'''
# 1. ONE LINE: unpack the tuple into year, month and day.
date = (2026, 12, 5)
year, month, day = date
#print(year, month, day)

# 2. ONE LINE: swap the values of first and last.
first = "Ana"
last = "Luis"
first, last = last, first


# 3. The total of all the amounts, unpacking each tuple in the for.
#    Store it in total.
payments = [("Ana", 120), ("Luis", 80), ("Marta", 200)]
total = 0 
for name, amount in payments: 
    total = amount + total
print(total)
# --- Tests ---
print("1. date:", year == 2026 and month == 12 and day == 5)
print("2. swap:", first == "Luis" and last == "Ana")
print("3. total:", total == 400)
'''

'''
emails = ["ana@mail.com", "luis@mail.com", "ana@mail.com", "marta@mail.com", "luis@mail.com"]

# 1. ONE LINE: how many DIFFERENT emails there are. Store it in unique_count.
unique_count = len(set(emails))


monday = {"ana", "luis", "marta"}
tuesday = {"luis", "pedro", "marta"}

# 2. ONE LINE: who came BOTH days. Store it in both_days.
both_days = monday & tuesday

# 3. ONE LINE: who came on Monday but NOT on Tuesday. Store it in only_monday.
only_monday = monday - tuesday

# --- Tests ---
print("1. unique_count:", unique_count == 3)
print("2. both_days:", both_days == {"luis", "marta"})
print("3. only_monday:", only_monday == {"ana"})
'''