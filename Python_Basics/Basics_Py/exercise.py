#Task: Write a program that checks if a number is positive, negative, or zero.
number = 5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


#Task: Ask the user for their age and print whether they can vote or cannot vote.
user = input("Enter Age:").strip()
age = int(user)

if age >= 18:
    print("You are eligible")
else:
    print("You are not yet 18")

#Task: Ask the user for their score (0–100) and print the grade based on this system:
user = input("Enter Grade:").strip()
score = int(user)

if score >= 90 and score <= 100:
    print("Grade A")
elif score < 90 and score >= 80:
    print("Grade B")
elif score < 80 and score >= 70:
    print("Grade C")
elif score < 70 and score >= 60:
    print("Grade D")
else:
    print("Grade F")
