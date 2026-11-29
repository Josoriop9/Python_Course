# Lesson 2 · Review
# Replace each None with your code. The tests at the bottom should print True.

# 1. Grade: "A" if 90 or more, "B" if 80 or more, "C" if 70 or more, otherwise "F".
score = 85
if score > 90: 
    grade = "A"
elif score > 80:
    grade = "B"
elif score > 70:
    grade = "C"
else: 
    grade = "F"

# 2. Multiple of 3: True or False, in one line, without if.
number = 21
is_multiple_of_3 = number % 3 == 0

# 3. Free shipping: True if the order is over 100 OR the customer is premium.
order_total = 80
is_premium = True
if order_total > 100 or is_premium: 
    free_shipping = True
else:
    free_shipping = False

# 4. Weekend: "weekend" if the day is "saturday" or "sunday",
#    otherwise "weekday". The day can come in any upper/lower case.
day = "Sunday"
day_lower = day.lower()
if day_lower == "saturday" or day_lower == "sunday":
    day_type = "weekend"
else:
    day_type = "weekday"

# --- Tests ---
print(grade == "B")
print(is_multiple_of_3 == True)
print(free_shipping == True)
print(day_type == "weekend")
