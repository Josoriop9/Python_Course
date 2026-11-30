# Lesson 04 · Exercises: strings
# Write your code under each exercise. Use as many lines as you need.
# Each answer must end up stored in the box the exercise names.


# 1. Clean the name: no extra spaces, each word capitalized.
#    Store it in clean_name.
raw_name = "   jUAN carlos  "
clean_name = raw_name.strip().title()

# 2. How many words the sentence has. Store it in word_count.
sentence = "I love learning Python every day"


# 3. How many times the letter "a" appears, WITHOUT .count().
#    Store it in a_count.
text = "banana bread"


# 4. ONE LINE: the email is valid if it contains "@" AND ends with ".com".
#    Store True or False in is_valid.
email = "juan@mail.com"


# 5. The initials in upper case. Store them in initials.
#    Hint: split, then build a new string from "" with the first letter of each word.
full_name = "juan carlos osorio"


# 6. The words in reverse order. Store it in reversed_sentence.
phrase = "hello beautiful world"


# 7. The numbers come in one string separated by ";". Add them up.
#    Store it in total.
data = "10;20;30;40"


# 8. Palindrome, ignoring spaces and upper case. Store True or False in is_palindrome.
question = "Was it a car or a cat I saw"


# --- Tests (remove the # from each one when you finish that exercise) ---
print("1. clean_name:", clean_name == "Juan Carlos")
# print("2. word_count:", word_count == 6)
# print("3. a_count:", a_count == 4)
# print("4. is_valid:", is_valid == True)
# print("5. initials:", initials == "JCO")
# print("6. reversed_sentence:", reversed_sentence == "world beautiful hello")
# print("7. total:", total == 100)
# print("8. is_palindrome:", is_palindrome == True)
