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