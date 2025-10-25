# Name: Kunaal Singh
# Date: 7 October 2025
# Project Title: Daily Calorie Tracker

import datetime

# ---------------------------
# Task 1: Setup & Introduction
# ---------------------------
print("===============================================")
print("       Welcome to the Daily Calorie Tracker     ")
print("===============================================")
print("This tool helps you record your meals and calories,")
print("calculate your total and average intake, and compare")
print("against your daily calorie limit.\n")

# ---------------------------
# Task 2: Input & Data Collection
# ---------------------------
meal_names = []
meal_calories = []

num_meals = int(input("How many meals do you want to log today? "))

for i in range(num_meals):
    print(f"\nMeal {i + 1}:")
    meal = input("Enter meal name: ")
    calories = float(input("Enter calorie amount: "))
    meal_names.append(meal)
    meal_calories.append(calories)

# ---------------------------
# Task 3: Calorie Calculations
# ---------------------------
total_calories = sum(meal_calories)
average_calories = total_calories / num_meals

daily_limit = float(input("\nEnter your daily calorie limit: "))

# ---------------------------
# Task 4: Exceed Limit Warning System
# ---------------------------
if total_calories > daily_limit:
    status_message = "⚠️ Warning: You have exceeded your daily calorie limit!"
else:
    status_message = "✅ Great job! You are within your daily calorie limit."

# ---------------------------
# Task 5: Neatly Formatted Output
# ---------------------------
print("\n===============================================")
print("               DAILY CALORIE REPORT             ")
print("===============================================")
print(f"{'Meal Name':<15}{'Calories'}")
print("-----------------------------------------------")

for meal, cal in zip(meal_names, meal_calories):
    print(f"{meal:<15}{cal:.2f}")

print("-----------------------------------------------")
print(f"{'Total:':<15}{total_calories:.2f}")
print(f"{'Average:':<15}{average_calories:.2f}")
print("-----------------------------------------------")
print(status_message)
print("===============================================\n")

# ---------------------------
# Task 6 (Bonus): Save Session Log to File
# ---------------------------
save_log = input("Do you want to save this session? (yes/no): ").strip().lower()

if save_log == "yes":
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"calorie_log_{timestamp}.txt"

    with open(filename, "w") as file:
        file.write("==== DAILY CALORIE TRACKER LOG ====\n")
        file.write(f"Date/Time: {datetime.datetime.now()}\n\n")
        file.write(f"{'Meal Name':<15}{'Calories'}\n")
        file.write("-----------------------------------\n")
        for meal, cal in zip(meal_names, meal_calories):
            file.write(f"{meal:<15}{cal:.2f}\n")
        file.write("-----------------------------------\n")
        file.write(f"{'Total:':<15}{total_calories:.2f}\n")
        file.write(f"{'Average:':<15}{average_calories:.2f}\n\n")
        file.write(status_message + "\n")
        file.write("===================================\n")

    print(f"\nSession saved successfully to file: {filename}\n")
else:
    print("\nSession not saved. Goodbye!\n")

#thankyou