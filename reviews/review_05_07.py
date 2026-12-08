# Review · Lessons 05 to 07
# One exercise at a time. When you finish one, wrap it in ''' like before.
# You don't call the functions: the tests call them for you.


# =========================================================
# 1. DICTIONARY + FUNCTION
# =========================================================
# A function called best_seller that receives a dictionary of sales
# (item -> units sold) and RETURNS the NAME of the item that sold the most.

'''
def best_seller(sales):
    best_item = ""
    units_sold = 0
    for item, units in sales.items(): 
        if units > units_sold:
            units_sold = units
            best_item = item
    return best_item


# --- Tests ---
print("1. coffee:", best_seller({"coffee": 30, "tea": 12, "juice": 25}) == "coffee")
print("1. juice:", best_seller({"coffee": 10, "tea": 12, "juice": 25}) == "juice")
'''

'''
# =========================================================
# 2. COUNT BY KEY + FUNCTION
# =========================================================
# A function called count_words that receives a sentence and RETURNS
# a dictionary with how many times each word appears.
# Ignore upper/lower case: "The" and "the" are the same word.

def count_words(sentence):
    words = sentence.lower().split()
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    return count


# --- Tests ---
print("2. simple:", count_words("to be or not to be") == {"to": 2, "be": 2, "or": 1, "not": 1})
print("2. caps:", count_words("The cat and THE hat") == {"the": 2, "cat": 1, "and": 1, "hat": 1})
'''

# =========================================================
# 3. DICTIONARY + try/except + raise
# =========================================================
# A function called buy that receives the stock (a dictionary),
# an item and a quantity.
#   - If the item is not in the stock     -> return "unknown item"
#                                            (use try / except KeyError)
#   - If the quantity is more than what's left -> raise ValueError("not enough stock")
#   - Otherwise, subtract the quantity from that item's stock
#     and return how many are left.

stock = {"coffee": 10, "tea": 3}
def buy(stock, item, quantity):
    try:
        left = stock[item]
    except KeyError:
        return "unknown item"
    
    if quantity > left:
        raise ValueError("not enough stock")
    else:
        stock[item] = stock[item] - quantity
        return stock[item]

# --- Tests ---
print("3. normal:", buy(stock, "coffee", 4) == 6)
print("3. updated:", stock["coffee"] == 6)
print("3. unknown:", buy(stock, "juice", 1) == "unknown item")
try:
    buy(stock, "tea", 5)
    print("3. not enough: False")
except ValueError as error:
    print("3. not enough:", str(error) == "not enough stock")


