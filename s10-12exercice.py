#S10 exercice

#ex1

age1 = int(input("Enter age of friend 1: "))
age2 = int(input("Enter age of friend 2: "))
age3 = int(input("Enter age of friend 3: "))

if age1 < 18 or age2 < 18 or age3 < 18:
    print("You can not drink alcohol")
else:
    print("What do you want to drink?")

#ex2
temp = float(input("Enter temperature in Celsius: "))

if 15 <= temp <= 35:
    print("Amazing weather!")
elif 5 <= temp < 15:
    print("a little bit chilly!")
elif 0 <= temp < 5:
    print("This is freezing!")
elif temp < -10 or temp > 35:
    print("Stay at home!")

#ex3

score = int(input("Enter exam score (0-100): "))

if 90 <= score <= 100:
    print("Grade: A")
elif 80 <= score <= 89:
    print("Grade: B")
elif 70 <= score <= 79:
    print("Grade: C")
elif 60 <= score <= 69:
    print("Grade: D")
else:
    print("Grade: F")

#ex4

credits = int(input("Enter number of credits earned: "))

if credits < 7:
    print("Freshman")
elif credits < 16:
    print("Sophomore")
elif credits < 26:
    print("Junior")
else:
    print("Senior")

#ex5

weight = float(input("Enter weight in pounds: "))
height = float(input("Enter height in inches: "))

bmi = (weight * 720) / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")

if bmi < 19:
    print("You are below the healthy range.")
elif 19 <= bmi <= 25:
    print("You are within the healthy range.")
else:
    print("You are above the healthy range.")

#ex6
age = int(input("Enter your age: "))
years_citizen = int(input("Enter years of US citizenship: "))

if age >= 30 and years_citizen >= 9:
    print("Eligible for the Senate.")
else:
    print("Not eligible for the Senate.")

if age >= 25 and years_citizen >= 7:
    print("Eligible for the House of Representatives.")
else:
    print("Not eligible for the House of Representatives.")

#s11exercice

#ex1and2
import math

def sphereArea(radius):
    return 4 * math.pi * radius ** 2

def sphereVolume(radius):
    return (4/3) * math.pi * radius ** 3

r = float(input("Enter sphere radius: "))
print(f"Surface area: {sphereArea(r):.4f}")
print(f"Volume: {sphereVolume(r):.4f}")

#ex3
def sumN(n):
    return n * (n + 1) // 2

def sumNCubes(n):
    return (n * (n + 1) // 2) ** 2

n = int(input("Enter n: "))
print(f"Sum of first {n} natural numbers: {sumN(n)}")
print(f"Sum of cubes of first {n} natural numbers: {sumNCubes(n)}")

#ex4
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

n = int(input("Enter n: "))
print(f"Fibonacci({n}) = {fibonacci(n)}")

#s12exercice

#ex1
score = int(input("Enter quiz score (0-5): "))

grades = {5: "A", 4: "B", 3: "C", 2: "D", 1: "F", 0: "F"}

if score in grades:
    print(f"Grade: {grades[score]}")
else:
    print("Invalid score.")

#ex2
score = int(input("Enter exam score (0-100): "))

if 90 <= score <= 100:
    print("Grade: A")
elif 80 <= score <= 89:
    print("Grade: B")
elif 70 <= score <= 79:
    print("Grade: C")
elif 60 <= score <= 69:
    print("Grade: D")
elif score < 60:
    print("Grade: F")
else:
    print("Invalid score.")

#ex3
phrase = input("Enter a phrase: ")
acronym = "".join(word[0].upper() for word in phrase.split())
print(f"Acronym: {acronym}")

#ex4
sentence = input("Enter a sentence: ")
word_count = len(sentence.split())
print(f"Number of words: {word_count}")

#ex5
sentence = input("Enter a sentence: ")
words = sentence.split()
avg_length = sum(len(word) for word in words) / len(words)
print(f"Average word length: {avg_length:.2f}")

#ex6
sentence = input("Enter a sentence: ")
letter_count = sum(1 for c in sentence if c.isalpha())
print(f"Number of letters: {letter_count}")

#ex7

days = {1: "Monday", 2: "Tuesday", 3: "Wednesday",
        4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"}

n = int(input("Enter a number from 1 to 7: "))

if n in days:
    print(f"Day: {days[n]}")
else:
    print("Invalid input. Please enter a number between 1 and 7.")


