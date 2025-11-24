print("Welcome to my Python program!")

hours = input("How many hours did you work today? ")

try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

weekly_hours = hours * 5

print(f"You are on track to work {weekly_hours} hours this week.")
