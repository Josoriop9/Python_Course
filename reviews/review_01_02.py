# Final review · Lessons 01 and 02
# How to read the instructions:
#   "ONE LINE"  -> replace None with a single line of code.
#   "BLOCK"     -> delete the comment and write several lines (if / elif / else).
# The tests at the bottom should all print True.


# 1. Convert seconds into hours, minutes and seconds.
seconds_total = 3725

# ONE LINE: whole hours.
hours = seconds_total // 3600

# ONE LINE: whole minutes left after the hours.
#   Hint: first take what's left after the hours, then see how many minutes fit.
left_after_hours = seconds_total % 3600
minutes = left_after_hours // 60


# ONE LINE: seconds left after the minutes.
seconds = left_after_hours % 60


# 2. Both values come as text. Total price, rounded to 2 decimals.
price_text = "19.99"
quantity_text = "4"

# ONE LINE
price = float(price_text)
quantity = int(quantity_text)
total = round(price * quantity, 2)

# 3. Discount: if the total is OVER 50, take 10% off; otherwise it stays the same.
#    Round the final price to 2 decimals.

# BLOCK: write an if / else that stores the result in final_price.
if total > 50:
    final_price = round(total * 0.90, 2)
    print(final_price)
else:
    final_price = total

# 4. Age group: "kid" if under 13, "teen" if 13 to 17, "adult" if 18 or more.

# BLOCK: write an if / elif / else that stores the group in group.
age = 15
if age < 13: 
    group = "kid"
elif age <= 17:
    group = "teen"
else:
    group = "adult"

# 5. Can vote: True only if age is 18 or more AND is a citizen.
is_citizen = True
# ONE LINE, without if.
can_vote = is_citizen and age >= 18




# 6. Ticket: one sentence with an f-string, exactly like this:
#    "Total: 79.96, you pay 71.96"
# ONE LINE
ticket = (f"Total: {total}, you pay {final_price}")
print(ticket)


# --- Tests ---
print("1. hours:", hours == 1)
print("1. minutes:", minutes == 2)
print("1. seconds:", seconds == 5)
print("2. total:", total == 79.96)
print("3. final_price:", final_price == 71.96)
print("4. group:", group == "teen")
print("5. can_vote:", can_vote == False)
print("6. ticket:", ticket == "Total: 79.96, you pay 71.96")

# --- When everything is True, test the edges ---
# age = 13 -> "teen"    age = 18 -> "adult"    age = 12 -> "kid"
# price_text = "12.50" -> total 50.0, and since it's not OVER 50, no discount.
