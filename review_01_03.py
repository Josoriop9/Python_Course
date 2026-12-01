# Quick review · Lessons 01 to 03
# Write your code under each exercise. Use as many lines as you need.

# 1. LESSON 01: split 200 minutes into hours and minutes.
#    Store them in hours and minutes.
minutes_total = 200
hours = minutes_total // 60
#print(hours)
minutes = minutes_total % 60
#print(minutes)

# 2. LESSON 01: the price comes as text. Total for 3 units, rounded to 2 decimals.
#    Store it in total.
price_text = "12.50"
quantity = 3
total = round(float(price_text) * quantity, 2)

# 3. LESSON 02: "hot" if the temperature is OVER 25, "nice" if it's 15 or more,
#    otherwise "cold". Store it in weather.
temperature = 28
if temperature > 25:
    weather = "hot"
elif temperature >= 15:
    weather = "nice"
else:
    weather = "cold"
#print(weather)

# 4. LESSON 02, ONE LINE: can rent a car only if age is 25 or more
#    AND has a license. Store True or False in can_rent.
age = 23
has_license = True
can_rent = age >= 25 and has_license

# 5. LESSON 03, COUNTER: how many scores are 70 or more. Store it in passed.
scores = [55, 70, 90, 70, 40, 100]
passed = 0
for score in scores: 
    if score >= 70: 
        passed = passed + 1
#print(counter)

# 6. LESSON 03, FILTER: a new list with the scores UNDER 70, in the same order.
#    Store it in failed.
failed = []
for score in scores:
    if score < 70: 
        failed.append(score)


# --- Tests (remove the # from each one when you finish that exercise) ---
print("1. hours:", hours == 3)
print("1. minutes:", minutes == 20)
print("2. total:", total == 37.5)
print("3. weather:", weather == "hot")
print("4. can_rent:", can_rent == False)
print("5. passed:", passed == 4)
print("6. failed:", failed == [55, 40])
