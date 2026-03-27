# ============================================================
#  🐍 PYTHON LESSON 2 — Nuraiym's Practice File
#  Topics: print(), variables, strings, integers, floats
#  Run each section one at a time in Replit!
# ============================================================
#
#  HOW TO USE THIS FILE:
#  - Read the comment above each block
#  - Try to GUESS the output before you run it
#  - Change values and see what happens!
#  - The 🎯 challenges are YOUR turn to write code
# ============================================================


# ────────────────────────────────────────────────────────────
# PART 1 — print() BASICS
# ────────────────────────────────────────────────────────────

print("=" * 40)
print("        PART 1: print() BASICS")
print("=" * 40)

# The simplest thing Python can do — show text on screen
print("Hello, world!")
print("My name is Nuraiym")
print("I love drawing 🎨")

# print() can show numbers too (no quotes needed for numbers)
print(100)
print(3.14)

# print() with nothing inside = blank line (useful for spacing!)
print()
print("See that gap above? That was an empty print()!")

# You can print multiple things using commas
print("I am", 13, "years old")

# ✏️ Notice: commas add a space automatically between items



# ────────────────────────────────────────────────────────────
# PART 2 — VARIABLES: storing information
# ────────────────────────────────────────────────────────────

print()
print("=" * 40)
print("        PART 2: VARIABLES")
print("=" * 40)

# A variable is like a labelled box that holds data
# You CREATE a variable using the = sign (called assignment)

name = "Nuraiym"
age = 13
city = "Bishkek"
hobby = "drawing"

print(name)
print(age)
print(city)
print(hobby)

# ─── Variables can be UPDATED (the box gets new contents) ───

score = 0
print("Score before:", score)

score = 10          # we put a new value into the same box
print("Score after:", score)

score = score + 5   # take current value, add 5, store it back
print("Score after bonus:", score)

# ─── Useful shortcut for updating numbers ───
score += 3          # same as: score = score + 3
print("Score after shortcut:", score)

# 🎯 CHALLENGE: Create 3 variables about yourself
#    (your favourite food, your shoe size, your favourite number)
#    Then print all 3 using one print() per variable
#    YOUR CODE HERE ↓


# ────────────────────────────────────────────────────────────
# PART 3 — DATA TYPES: str, int, float, bool
# ────────────────────────────────────────────────────────────

print()
print("=" * 40)
print("        PART 3: DATA TYPES")
print("=" * 40)

# ── STRING (str): text, always inside quotes ──────────────
artist_name = "Nuraiym"
favourite_colour = "dark blue"
art_style = "pencil sketch"

print(type(artist_name))       # <class 'str'>
print(type(favourite_colour))  # <class 'str'>

# ── INTEGER (int): whole numbers, no quotes, no decimal ──
num_sketchbooks = 3
pencils_owned = 24
year_started_art = 2020

print(type(num_sketchbooks))   # <class 'int'>

# ── FLOAT: numbers WITH a decimal point ──────────────────
sketchbook_price = 250.50
canvas_width = 30.0         # even 30.0 is a float (has the dot!)
discount_rate = 0.15        # 15% written as a decimal

print(type(sketchbook_price))  # <class 'float'>

# ── BOOLEAN (bool): only True or False (capital T / F!) ──
is_artist = True
has_paints = False
lesson_complete = False

print(type(is_artist))         # <class 'bool'>

# 🔍 EXPERIMENT: What happens if you type true (lowercase)?
#    Uncomment the line below and run it to find out:
# print(true)



# ────────────────────────────────────────────────────────────
# PART 4 — STRINGS: doing things with text
# ────────────────────────────────────────────────────────────

print()
print("=" * 40)
print("        PART 4: STRING TRICKS")
print("=" * 40)

first_name = "Nuraiym"
last_name = "Mamytova"

# ── Joining strings together (called CONCATENATION) ──────
full_name = first_name + " " + last_name
print(full_name)                           # Nuraiym Mamytova

# ── f-strings: the BEST way to mix variables into text ───
# Put f before the quote, then use {variable} inside
age = 13
print(f"My name is {first_name} and I am {age} years old.")
print(f"Welcome to Python, {first_name}! 🐍")

# f-strings can even do MATH inside the curly braces!
birth_year = 2026 - age
print(f"I was born around {birth_year}.")

# ── String methods: built-in tools for text ──────────────
message = "hello from python"

print(message.upper())          # HELLO FROM PYTHON
print(message.capitalize())     # Hello from python
print(message.title())          # Hello From Python
print(len(message))             # 17  ← counts all characters including spaces

# ── Repeating strings ────────────────────────────────────
print("-" * 30)                 # prints - thirty times
print("🌟 " * 5)               # prints the star 5 times

# 🎯 CHALLENGE: Using an f-string, print a sentence that says:
#    "Hi! I am [your name], I am [your age] years old,
#     and I was born in [calculate the year]."
#    YOUR CODE HERE ↓



# ────────────────────────────────────────────────────────────
# PART 5 — INTEGERS & FLOATS: doing maths
# ────────────────────────────────────────────────────────────

print()
print("=" * 40)
print("        PART 5: NUMBERS & MATHS")
print("=" * 40)

# ── Basic operators ───────────────────────────────────────
a = 20
b = 6

print(f"{a} + {b} =", a + b)   # 26   addition
print(f"{a} - {b} =", a - b)   # 14   subtraction
print(f"{a} * {b} =", a * b)   # 120  multiplication
print(f"{a} / {b} =", a / b)   # 3.333... division (always gives float)
print(f"{a} // {b} =", a // b) # 3    floor division (drops the decimal)
print(f"{a} % {b} =", a % b)   # 2    modulo = REMAINDER after dividing
print(f"{a} ** 2 =", a ** 2)   # 400  exponent (power)

# ── int vs float: what happens when you mix them? ─────────
x = 5       # int
y = 2.0     # float

result = x + y
print(f"{x} + {y} = {result}")    # 7.0  ← mixing int+float gives float
print(type(result))                # <class 'float'>

# ── Rounding floats ───────────────────────────────────────
pi = 3.14159265
print(round(pi, 2))    # 3.14  ← round to 2 decimal places
print(round(pi, 4))    # 3.1416

# ── Converting between types ──────────────────────────────
num_as_string = "42"        # this is a STRING "42", not a number
num_as_int = int(num_as_string)  # convert str → int

print(type(num_as_string))  # str
print(type(num_as_int))     # int
print(num_as_int + 8)       # 50 — now we can do maths with it!

price = 199
print(float(price))         # 199.0 — convert int to float

# 🎯 CHALLENGE: A brush set costs 120.5 som. You buy 3 of them.
#    Create variables for the price and quantity,
#    calculate the total, and print it in a nice f-string sentence.
#    YOUR CODE HERE ↓



# ────────────────────────────────────────────────────────────
# PART 6 — USE CASES: real-world mini examples
# ────────────────────────────────────────────────────────────

print()
print("=" * 40)
print("     PART 6: REAL-WORLD USE CASES")
print("=" * 40)

# ── USE CASE 1: A simple temperature converter ─────────────
print("\n🌡️  Temperature Converter")
celsius = 37.0
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")

# ── USE CASE 2: Counting words in a sentence ──────────────
print("\n📝  Word Counter")
sentence = "I love drawing landscapes with pencils and charcoal"
word_count = len(sentence.split())
char_count = len(sentence)
print(f"Sentence: '{sentence}'")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")

# ── USE CASE 3: Simple grade calculator ───────────────────
print("\n📊  Grade Calculator")
math_score = 88
science_score = 92
english_score = 79
art_score = 98

total = math_score + science_score + english_score + art_score
average = total / 4
print(f"Scores: Math={math_score}, Science={science_score}, English={english_score}, Art={art_score}")
print(f"Total: {total}")
print(f"Average: {round(average, 1)}")

# ── USE CASE 4: Checking if a number is even or odd ───────
print("\n🔢  Even or Odd Checker")
number = 17
remainder = number % 2       # if remainder is 0 → even, else → odd

print(f"Number: {number}")
print(f"Remainder when divided by 2: {remainder}")
# (We'll use if/else later — for now just read the remainder!)

# 🎯 CHALLENGE: Change the number to 42 and run it again.
#    What's the remainder? What does that tell you?



# ────────────────────────────────────────────────────────────
# 🎨  MINI PROJECT — The Artist Profile Generator
# ────────────────────────────────────────────────────────────
#
#  This is your MAIN PROJECT for today.
#  Fill in YOUR real information below, then run it.
#  The program will generate your personal artist profile card!
#
#  Steps:
#  1. Fill in all the variables with YOUR information
#  2. Run the program
#  3. Try changing things — what if you add a second art style?
#  4. BONUS: Add 2 more facts about yourself
# ────────────────────────────────────────────────────────────

print()
print()
print("*" * 50)
print("*" + " " * 48 + "*")
print("*" + "   🎨  ARTIST PROFILE GENERATOR  🎨".center(48) + "*")
print("*" + " " * 48 + "*")
print("*" * 50)
print()

# ── FILL IN YOUR INFO HERE ──────────────────────────────

artist_name       = "Nuraiym"          # your name
artist_age        = 13                 # your age (int)
artist_city       = "Bishkek"          # your city
years_drawing     = 4                  # how long you've been drawing (int)
art_style_1       = "pencil sketching" # your main art style
art_style_2       = "landscape"        # a second style or theme
favourite_subject = "mountains"        # what you love to draw
inspired_by       = "my grandfather"   # who inspires you
num_sketchbooks   = 5                  # how many sketchbooks you've filled (int)
rating            = 9.5                # your own self-rating out of 10 (float)

# ── CALCULATED VALUES ────────────────────────────────────
started_year    = 2026 - years_drawing
pages_estimated = num_sketchbooks * 80   # assume ~80 pages per sketchbook

# ── PROFILE CARD OUTPUT ──────────────────────────────────
print(f"  NAME         : {artist_name.upper()}")
print(f"  AGE          : {artist_age}")
print(f"  FROM         : {artist_city}")
print(f"  STARTED      : {started_year} ({years_drawing} years ago)")
print()
print(f"  STYLES       : {art_style_1.title()} & {art_style_2.title()}")
print(f"  LOVES TO DRAW: {favourite_subject.title()}")
print(f"  INSPIRED BY  : {inspired_by.title()}")
print()
print(f"  SKETCHBOOKS  : {num_sketchbooks} completed")
print(f"  PAGES DRAWN  : ~{pages_estimated} pages")
print(f"  SELF-RATING  : {rating}/10 ⭐")
print()
print("-" * 50)
print(f"  \"{artist_name} started with pencils at age")
print(f"  {2026 - years_drawing - artist_age + artist_age}.")
print(f"  {pages_estimated} pages later, the journey continues.\"")
print("-" * 50)
print()

# ── BONUS CHALLENGES ─────────────────────────────────────
#
# 🎯 BONUS 1: Add a variable called dream_gallery (a city where
#    you'd love to exhibit your art someday) and include it in
#    the profile card output.
#
# 🎯 BONUS 2: Add a variable called art_supplies (a string
#    listing your favourite tools, e.g. "pencil, charcoal, ink")
#    and print it in the card.
#
# 🎯 BONUS 3 (hard!): Calculate what year you'll turn 18
#    and print: "Nuraiym will be 18 in [year]."
#    (Hint: use your age and the current year 2026)
#
# YOUR BONUS CODE HERE ↓


print()
print("🐍 End of Lesson 2 Practice File — Great work today!")
print()
