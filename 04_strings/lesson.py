# Lesson 04 · Strings
# Run this file and read it top to bottom.


# =========================================================
# 1. A STRING IS A SEQUENCE OF CHARACTERS
# =========================================================
# It works a lot like a list of letters.
word = "python"
#  index:  0 1 2 3 4 5
#          p y t h o n
#  negative -6      -1
print(len(word))    # 6
print(word[0])      # p  -> the first
print(word[-1])     # n  -> the last
# print(word[10])   # IndexError: position doesn't exist


# =========================================================
# 2. SLICES [start:end:step] (end NOT included)
# =========================================================
print(word[0:3])    # pyt
print(word[2:])     # thon  -> from 2 to the end
print(word[:2])     # py    -> from the start to 2
print(word[::-1])   # nohtyp -> reversed
print(word[::2])    # pto   -> every second letter


# =========================================================
# 3. STRINGS CAN'T BE CHANGED IN PLACE
# =========================================================
# word[0] = "P"     # TypeError: strings are immutable
# Methods don't change the original: they hand back a NEW string.
shout = word.upper()
print(word, shout)  # python PYTHON
# If you want to keep the result, store it: word = word.upper()


# =========================================================
# 4. CHANGING CASE
# =========================================================
name = "jUAN carlos"
print(name.lower())        # juan carlos
print(name.upper())        # JUAN CARLOS
print(name.title())        # Juan Carlos   -> each word capitalized
print(name.capitalize())   # Juan carlos   -> only the first letter


# =========================================================
# 5. CLEANING
# =========================================================
messy = "   hello world   "
print(messy.strip())               # "hello world" -> spaces at both ends
print(messy.lstrip())              # "hello world   " -> only left
print(messy.rstrip())              # "   hello world" -> only right
print("a-b-c".replace("-", " "))   # "a b c"
print("hello world".replace(" ", ""))   # "helloworld"

# Methods can be chained, left to right:
print("   jUAN  ".strip().title())  # Juan


# =========================================================
# 6. ASKING A STRING QUESTIONS
# =========================================================
email = "juan@mail.com"
print("@" in email)               # True  -> is it inside?
print("x" not in email)           # True
print(email.startswith("juan"))   # True
print(email.endswith(".com"))     # True
print(email.count("m"))           # 2     -> how many times
print(email.find("@"))            # 4     -> position of the first match (-1 if none)

print("2026".isdigit())           # True  -> only digits?
print("abc".isalpha())            # True  -> only letters?
print("ab1".isalpha())            # False


# =========================================================
# 7. SPLIT AND JOIN: text <-> list
# =========================================================
sentence = "i love learning python"
words = sentence.split()           # split on spaces
print(words)                       # ['i', 'love', 'learning', 'python']
print(len(words))                  # 4 -> number of words

data = "10,20,30"
parts = data.split(",")            # split on any character you choose
print(parts)                       # ['10', '20', '30'] -> still TEXT

print(" ".join(words))             # i love learning python
print("-".join(words))             # i-love-learning-python
print(" ".join(words[::-1]))       # python learning love i

# split gives TEXT. To do math, convert each piece with int() or float().
total = 0
for part in parts:
    total = total + int(part)
print(total)                       # 60


# =========================================================
# 8. LOOPING THROUGH LETTERS
# =========================================================
for letter in "hey":
    print(letter)                  # h, e, y

# COUNTER over letters: how many vowels?
vowels = 0
for letter in "Murcielago":
    if letter.lower() in "aeiou":
        vowels = vowels + 1
print(vowels)                      # 5

# BUILDING a new string, letter by letter (accumulator with text).
# It starts as "" (empty string), like a total starts at 0.
no_spaces = ""
for letter in "a b c":
    if letter != " ":
        no_spaces = no_spaces + letter
print(no_spaces)                   # abc


# =========================================================
# 9. CLASSIC: PALINDROME
# =========================================================
phrase = "Anita lava la tina"
clean = phrase.lower().replace(" ", "")
print(clean == clean[::-1])        # True -> reads the same both ways


# =========================================================
# 10. SPECIAL CHARACTERS
# =========================================================
print("line 1\nline 2")            # \n = new line
print("col1\tcol2")                # \t = tab
print("It's fine")                 # double quotes let you use '
print('She said "hi"')             # single quotes let you use "


# =========================================================
# 11. BREAK SOMETHING ON PURPOSE (remove the # to see the error)
# =========================================================
# word[0] = "P"           # TypeError: strings can't be changed
# print("Age: " + 32)     # TypeError: can't join text and a number


# =========================================================
# REMEMBER
# =========================================================
# - A string is like a list of letters: index from 0, slices, [::-1].
# - Methods hand back a NEW string. Store it if you want to keep it.
# - Compare in lower case: text.lower() before checking.
# - split turns text into a list; join turns a list into text.
# - Pieces from split are TEXT: convert with int() or float().
# - Building text: start with "" and add letters, like a total starts at 0.
