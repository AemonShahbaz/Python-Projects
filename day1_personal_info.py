import datetime

def main():
    """Personal goal tracker script"""

    # --- Collect user input ---
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    city = input("Enter your city: ")
    goal = input("What's your goal? ")
    days_to_complete = int(input("How many days will you take to achieve it? "))

    # --- Calculate dates ---
    start_date = datetime.date.today()
    end_date = start_date + datetime.timedelta(days=days_to_complete)
    remaining_days = (end_date - start_date).days

    # --- Print formatted output ---
    print("\n--- Personal Goal Tracker ---")
    print(f"Hi, I'm {name} from {city}")
    print(f"I'm {age} years old")
    print(f"My goal: {goal}")
    print(f"I'll achieve this by {end_date.strftime('%B %d, %Y')}")
    print(f"Days remaining: {remaining_days}")

    # --- Motivational Message ---
    print("Keep pushing forward 🚀 You got this!")

if __name__ == "__main__":
    main()