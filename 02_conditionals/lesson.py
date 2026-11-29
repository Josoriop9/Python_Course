# Lesson 02 · Conditionals
# Run this file and read it top to bottom.


# =========================================================
# 1. COMPARISONS: a question that answers True or False
# =========================================================
age = 32
print(age == 32)   # True   equal      (== compares, = stores)
print(age != 40)   # True   not equal
print(age > 30)    # True   greater than
print(age >= 32)   # True   greater than or equal
print(age < 18)    # False  less than
print(age <= 32)   # True   less than or equal

# Edges: read the words carefully.
#   "over 50"        -> > 50     (50 does NOT count)
#   "50 or more"     -> >= 50    (50 counts)
#   "under 13"       -> < 13     (13 does NOT count)
#   "13 to 17"       -> <= 17    (17 counts)


# =========================================================
# 2. IF / ELSE: one path or the other
# =========================================================
if age >= 18:
    print("adult")
else:
    print("minor")
# Colon at the end, indentation inside. Without them: SyntaxError.


# =========================================================
# 3. IF / ELIF / ELSE: only the FIRST match runs
# =========================================================
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(grade)   # B

# Order matters: put the strictest condition first.
# Every branch stores into the SAME box (grade = ...).
# "else: False" stores nothing. It must be "else: grade = ...".

# Ask about the INPUT (score), store the ANSWER (grade).
# One variable, one purpose.


# =========================================================
# 4. AND / OR / NOT
# =========================================================
order_total = 80
is_premium = True
print(order_total > 100 and is_premium)   # False: BOTH must be true
print(order_total > 100 or is_premium)    # True:  ONE is enough
print(not is_premium)                     # False: the opposite

# Each side of and / or is a COMPLETE question.
day = "sunday"
print(day == "saturday" or day == "sunday")   # correct
# day == "saturday" or "sunday"  -> WRONG: always True,
# because the text "sunday" alone counts as True.


# =========================================================
# 5. THE ONE-LINE VERSION
# =========================================================
# If an if only stores True or False, the condition IS the answer.
age = 15
is_citizen = True

# Long way:
if age >= 18 and is_citizen:
    can_vote = True
else:
    can_vote = False

# Short way, same result:
can_vote = age >= 18 and is_citizen
print(can_vote)   # False

# No need for "is_citizen == True": is_citizen is already True or False.


# =========================================================
# 6. MULTIPLES AND EVEN NUMBERS WITH %
# =========================================================
# "Is it a multiple of n?" is always: number % n == 0
number = 21
print(number % 2 == 0)   # False -> 21 is odd
print(number % 3 == 0)   # True  -> 21 is a multiple of 3
# Always write the full comparison (== 0). Don't use "if number % 2:".

# Leap year: divisible by 4 and not by 100, OR divisible by 400
year = 2000
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(is_leap)   # True


# =========================================================
# 7. UPPER / LOWER CASE
# =========================================================
# "Sunday" and "sunday" are different texts. Convert before comparing.
day = "Sunday"
day_lower = day.lower()
if day_lower == "saturday" or day_lower == "sunday":
    day_type = "weekend"
else:
    day_type = "weekday"
print(day_type)   # weekend


# =========================================================
# 8. SHORTCUTS YOU'LL SEE LATER
# =========================================================
print(13 <= age <= 17)                      # chained comparison: True
print(day_lower in ["saturday", "sunday"])  # in a list: True
level = "high" if order_total > 50 else "normal"   # one-line if
print(level)   # high


# =========================================================
# 9. BREAK SOMETHING ON PURPOSE (remove the # to see the error)
# =========================================================
# if age > 18          <- SyntaxError: missing colon
#     print("hi")


# =========================================================
# REMEMBER
# =========================================================
# - Complete questions: == 0, and repeat the variable on each side of or.
# - Every branch stores into its box: else: box = value.
# - Strictest condition first in if / elif.
# - Check each edge on its own: the exact limit, 0, upper case.
# - True without quotes. "True" is text.
