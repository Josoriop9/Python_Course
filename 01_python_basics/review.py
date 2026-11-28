# Lesson 1 · Review
# Replace each None with your code. The tests at the bottom should print True.

# 1. Convert minutes into hours and minutes.
minutes = 135
hours = minutes // 60
remaining_minutes = minutes % 60

# 2. One sentence with an f-string, exactly like this:
#    "135 minutes is 2h 15m"
sentence = (f"135 minutes is 2h 15m")
print(sentence)

# 3. The price comes as text. Total for 3 units, rounded to 2 decimals.
price_text = "49.90"
quantity = 3
price = float(price_text)
total = price * quantity

# 4. Celsius to Fahrenheit: multiply by 9, divide by 5, add 32.
celsius = 30
fahrenheit = celsius * 9 / 5 + 32


# --- Tests ---
print(hours == 2)
print(remaining_minutes == 15)
print(sentence == "135 minutes is 2h 15m")
print(total == 149.7)
print(fahrenheit == 86.0)
