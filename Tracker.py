#Project: Daily Calorie Tracker CLI
# Student Name: Komal Gill
# Course: Programming for Problem Solving using Python
# -----------------------------------------------

print(" Welcome to the Daily Calorie Tracker CLI!")
print("This tool helps you record your meals and track daily calorie intake.\n")
meals = []
calories = []

num_meals = int(input("How many meals did you have today? "))

for i in range(num_meals):
    meal_name = input(f"Enter name of meal {i+1}: ")
    calorie_amount = float(input(f"Enter calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(calorie_amount)
    total_calories = sum(calories)
average_calories = total_calories / len(calories)

daily_limit = float(input("\nEnter your daily calorie limit: "))

print(f"\nTotal calories consumed: {total_calories}")
print(f"Average calories per meal: {average_calories:.2f}")
if total_calories > daily_limit:
    print(" Warning: You have exceeded your daily calorie limit!")
else:
    print("Great job! You are within your calorie limit.")
    print("\n--- Daily Calorie Summary ---")
print("Meal Name\tCalories")
print("-" * 30)

for meal, cal in zip(meals, calories):
    print(f"{meal}\t\t{cal}")

print("-" * 30)
print(f"Total:\t\t{total_calories}")
print(f"Average:\t{average_calories:.2f}\n")
import datetime

save = input("Would you like to save this session? (yes/no): ").lower()

if save == "yes":
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("calorie_log.txt", "w") as file:
        file.write(f"Session Log - {timestamp}\n")
        file.write("-" * 30 + "\n")
        for meal, cal in zip(meals, calories):
            file.write(f"{meal}\t{cal}\n")
        file.write("-" * 30 + "\n")
        file.write(f"Total:\t{total_calories}\n")
        file.write(f"Average:\t{average_calories:.2f}\n")
        if total_calories > daily_limit:
            file.write("Status: Exceeded daily limit \n")
        else:
            file.write("Status: Within daily limit \n")

    print("Session successfully saved to calorie_log.txt!")
