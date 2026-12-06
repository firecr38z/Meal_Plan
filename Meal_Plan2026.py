import csv
from fractions import Fraction
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

RECIPES_FILE = BASE_DIR / "Recipes" / "Wb_Recipes.csv"
CALENDAR_FILE = BASE_DIR / "Calendars" / "calendar.csv"

CALENDAR_FILE.parent.mkdir(exist_ok=True)

RECIPE_HEADERS = [
    "Recipe Name",
    "Type",
    "Prep Time",
    "Cook Time",
    "Servings",
    "Amount",
    "Measurement",
    "Ingredient",
    "Instruction",
]

def recipes():
    if not RECIPES_FILE.exists():
        print(f"\n Wb_Recipes.csv not found at: {RECIPES_FILE}. Create a recipe first!")
        return

    search_name = input("Enter recipe name to read: ").strip()

    if not search_name:
        print("Recipe search cannot be empty.")
        return

    matched_rows = []

    try:
        with open(RECIPES_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if search_name.lower() in row.get("Recipe Name", "").strip().lower():
                    matched_rows.append(row)

        if not matched_rows:
            print(f"\n Recipe '{search_name}' not found in Wb_Recipes.csv.")
            return
        recipe_names = sorted(set(row["Recipe Name"] for row in matched_rows))

        if len(recipe_names) > 1:
            print("\nMatching recipes:")

            for number, name in enumerate(recipe_names, start=1):
                print(f"{number}. {name}")

            choice = input("Select recipe number: ").strip()

            if not choice.isdigit() or not 1 <= int(choice) <= len(recipe_names):
                print("Invalid selection.")
                return

            selected_recipe = recipe_names[int(choice) - 1]

            matched_rows = [
                row for row in matched_rows
                if row["Recipe Name"] == selected_recipe
            ]

        first = matched_rows[0]
        print(f"\n=== {first['Recipe Name']} ===")
        print(
            f"Type: {first['Type']} | Prep: {first['Prep Time']} | "
            f"Cook: {first['Cook Time']} | Servings: {first['Servings']}"
        )

        print("\n Ingredients:")
        for row in matched_rows:
            ingr = row.get("Ingredient", "").strip()
            if ingr:
                amt = row.get("Amount", "").strip()
                meas = row.get("Measurement", "").strip()
                item = " ".join(f"{amt} {meas} {ingr}".split())
                print(f" - {item}")

        print("\n Instructions:")
        for row in matched_rows:
            step = row.get("Instruction", "").strip()
            if step:
                print(f" {step}")

    except PermissionError:
        print("Permission denied: Please close Wb_Recipes.csv in Excel and try again.")
    finally:
        print("\n Recipe search completed.")

def recipe_exists(recipe_name):
    if not RECIPES_FILE.exists():
        return False

    with open(RECIPES_FILE, mode="r", newline="",
              encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        for row in reader:
            if row.get("Recipe Name", "").strip().lower() == recipe_name.strip().lower():
                return True

    return False

def create_recipe_prompt():
    print("\n--- Create a New Recipe ---")
    recipe_name = input("Recipe name: ").strip()

    if not recipe_name:
        print("Recipe name cannot be empty.")
        return

    if recipe_exists(recipe_name):
        print("A recipe with this name already exists.")
        return

    recipe_type = input("Recipe type (e.g.,Vegan, Herbivore): ").strip()
    prep_time = input("Prep time (e.g., 10 mins): ").strip()
    cook_time = input("Cook time (e.g., 20 mins): ").strip()
    servings = input("Servings (e.g., 4): ").strip()

    ingredients = []
    print("\nEnter ingredients (leave 'Amount' blank and press Enter to finish):")
    while True:
        amount = input("Enter amount (e.g., 2, 1/2): ").strip()
        if not amount:
            break
        measurement = input(
            "Enter measurement (e.g., cups, tbsp, whole): "
        ).strip()
        ingredient = input("Enter ingredient name: ").strip()
        ingredients.append((amount, measurement, ingredient))

    instructions = []
    print("\nEnter instruction steps (leave blank and press Enter to finish):")
    step_num = 1
    while True:
        step = input(f"  Step {step_num}: ").strip()
        if not step:
            break
        instructions.append(step)
        step_num += 1

    new_recipe(
        recipe_name,
        recipe_type,
        cook_time,
        servings,
        prep_time,
        ingredients,
        instructions,
    )


def new_recipe(
    recipe_name,
    recipe_type,
    cook_time,
    servings,
    prep_time,
    ingredients,
    instructions,
):
    needs_header = not RECIPES_FILE.exists() or RECIPES_FILE.stat().st_size == 0
    total_rows = max(1, len(ingredients), len(instructions))

    try:
        with open(RECIPES_FILE, mode="a", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            if needs_header:
                writer.writerow(RECIPE_HEADERS)

            for i in range(total_rows):
                amt, meas, ingr = (
                    ingredients[i] if i < len(ingredients) else ("", "", "")
                )
                step = instructions[i] if i < len(instructions) else ""

                writer.writerow(
                    [
                        recipe_name,
                        recipe_type,
                        prep_time,
                        cook_time,
                        servings,
                        amt,
                        meas,
                        ingr,
                        step,
                    ]
                )
        print(f"Recipe '{recipe_name}' added to: {RECIPES_FILE}")
    except PermissionError:
        print("Permission denied: Please close Wb_Recipes.csv in Excel and try again.")


def calendar():
    search_date = input("Enter day or date to search: ").strip()
    try:
        with open(CALENDAR_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            found = False
            for row in reader:
                if search_date in row:
                    print("Found entry:", row)
                    found = True
            if not found:
                print("Entry Not Found in calendar.")
            else:
                print("Calendar search successful.")
    except FileNotFoundError:
        print(f"calendar.csv file not found at: {CALENDAR_FILE}")
    finally:
        print("Calendar search completed.")


def week_day():
    days = {
        "1": "Monday",
        "2": "Tuesday",
        "3": "Wednesday",
        "4": "Thursday",
        "5": "Friday",
        "6": "Saturday",
        "7": "Sunday",
    }
    meals = {"1": "Breakfast", "2": "Lunch", "3": "Dinner"}

    while True:
        print("\n--- Select Day of the Week ---")
        for num, day_name in days.items():
            print(f"{num}. {day_name}")
        print("8. Exit")

        day_choice = input("Enter day number (1-8): ").strip()
        if day_choice == "8":
            break
        if day_choice not in days:
            print("Invalid day. Please choose 1-8.")
            continue

        print(f"\n--- Select Meal for {days[day_choice]} ---")
        for num, meal_name in meals.items():
            print(f"{num}. {meal_name}")

        meal_choice = input("Enter meal number (1-3): ").strip()
        if meal_choice not in meals:
            print("Invalid meal. Please choose 1-3.")
            continue

        selected_day = days[day_choice]
        selected_meal = meals[meal_choice]
        recipe_name = input(
            f"Enter recipe for {selected_day} {selected_meal}: "
        ).strip()
        save_to_calendar(selected_day, selected_meal, recipe_name)



def save_to_calendar(day, meal_type, recipe):
    scheduled_meals = {}

    try:
        
        if CALENDAR_FILE.exists():
            with open(CALENDAR_FILE, mode="r", newline="",
                      encoding="utf-8-sig") as file:

                reader = csv.DictReader(file)

                for row in reader:
                    saved_day = row["Day"].strip().title()
                    saved_meal = row["Meal"].strip().title()

                    
                    key = (saved_day, saved_meal)
                    scheduled_meals[key] = row["Recipe"]

        key = (day.strip().title(), meal_type.strip().title())

        # Check whether a meal is being replaced
        previous_recipe = scheduled_meals.get(key)

        # Add or overwrite the selected meal
        scheduled_meals[key] = recipe

        # Rewrite the calendar with updated meals
        with open(CALENDAR_FILE, mode="w", newline="",
                  encoding="utf-8") as file:

            writer = csv.writer(file)
            writer.writerow(["Day", "Meal", "Recipe"])

            for (saved_day, saved_meal), saved_recipe in scheduled_meals.items():
                writer.writerow([
                    saved_day,
                    saved_meal,
                    saved_recipe
                ])

        # Display confirmation
        if previous_recipe is not None:
            print(f"\nUpdated {day} {meal_type}.")
            print(f"Previous recipe: {previous_recipe}")
            print(f"New recipe: {recipe}")
        else:
            print(f"\nSaved: {recipe} for {day} ({meal_type}).")

    except PermissionError:
        print("Permission denied: Please close calendar.csv in Excel.")


def view_grocery():
    
    if not CALENDAR_FILE.exists():
        print("\n calendar.csv not found. Add some meals to your calendar first!")
        return
        #skip add and continue to add known ingredients if no recipe
    if not RECIPES_FILE.exists():
        print("\n Wb_Recipes.csv not found. Create some recipes first!")
        return

    planned_recipes = []
    with open(CALENDAR_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            recipe = row.get("Recipe", "").strip()
            if recipe:
                planned_recipes.append(recipe)
            

    recipe_ingredients = {}
    with open(RECIPES_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name_key = row.get("Recipe Name", "").strip().lower()
            if not name_key:
                continue
            recipe_ingredients.setdefault(name_key, [])

            ingr = row.get("Ingredient", "").strip()
            if ingr:
                amt = row.get("Amount", "").strip()
                meas = row.get("Measurement", "").strip()
                item_str = " ".join(f"{amt} {meas} {ingr}".split())
                recipe_ingredients[name_key].append(item_str)


    if not planned_recipes:
        print("\nNo meals planned in calendar.csv yet.")
        return

    grocery_items = []
    missing_recipes = []

    for recipe_name in planned_recipes:
        key = recipe_name.lower()
        if key not in recipe_ingredients:
            missing_recipes.append(recipe_name)
        else:
            grocery_items.extend(recipe_ingredients[key])

    print("\n=== Weekly Grocery List ===")
    if grocery_items:
        for item in grocery_items:
            print(f" - {item}")
    else:
        print("No ingredients found from planned recipes.")

    if missing_recipes:
        print("\n[Note] Could not find these recipes in Wb_Recipes.csv:")
        for missing in sorted(set(missing_recipes)):
            print(f" * {missing}")

def view_calendar():
    days_menu = {
        "1": "Monday",
        "2": "Tuesday",
        "3": "Wednesday",
        "4": "Thursday",
        "5": "Friday",
        "6": "Saturday",
        "7": "Sunday",
    }

    while True:
        print("\n--- View Meal Calendar ---")
        print("1. Monday")
        print("2. Tuesday")
        print("3. Wednesday")
        print("4. Thursday")
        print("5. Friday")
        print("6. Saturday")
        print("7. Sunday")
        print("8. View Full Week")
        print("9. Back to Main Menu")

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "9":
            break
        if choice not in days_menu and choice != "8":
            print("Invalid entry. Please enter a number between 1 and 9.")
            continue

        # Load the latest saved meals from the CSV
        schedule = {day: [] for day in days_menu.values()}
        try:
            with open(
                CALENDAR_FILE, mode="r", newline="", encoding="utf-8-sig"
            ) as file:
                reader = csv.DictReader(file)
                for row in reader:
                    day = row.get("Day")
                    meal = row.get("Meal")
                    recipe = row.get("Recipe")
                    if day in schedule:
                        schedule[day].append(f"{meal}: {recipe}")
        except FileNotFoundError:
            print(
                f"\n calendar.csv not found at: {CALENDAR_FILE}. Add some meals first!"
            )
            break

        # Display either the full week or the single chosen day
        if choice == "8":
            print("\n=== Full Weekly Meal Calendar ===")
            for day in days_menu.values():
                print(f"\n{day}:")
                if schedule[day]:
                    for item in schedule[day]:
                        print(f"  - {item}")
                else:
                    print("  (No meals planned)")
        else:
            selected_day = days_menu[choice]
            print(f"\n=== Meals for {selected_day} ===")
            if schedule[selected_day]:
                for item in schedule[selected_day]:
                    print(f"  - {item}")
            else:
                print("  (No meals planned)")

def scale_servings():
    if not RECIPES_FILE.exists():
        print(f"\nWb_Recipes.csv not found at: {RECIPES_FILE}. Create a recipe first!")
        return

    search_name = input("Enter recipe name to scale: ").strip()
    if not search_name:
        print("Recipe search cannot be empty.")
        return

    matched_rows = []
    with open(RECIPES_FILE, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if search_name.lower() in row.get("Recipe Name", "").strip().lower():
                matched_rows.append(row)

    if not matched_rows:
        print(f"\nRecipe '{search_name}' not found.")
        return

    # Handle multiple recipe matches
    recipe_names = sorted(set(row["Recipe Name"] for row in matched_rows))
    if len(recipe_names) > 1:
        print("\nMatching recipes:")
        for number, name in enumerate(recipe_names, start=1):
            print(f"{number}. {name}")
        choice = input("Select recipe number: ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= len(recipe_names):
            print("Invalid selection.")
            return
        selected_recipe = recipe_names[int(choice) - 1]
        matched_rows = [row for row in matched_rows if row["Recipe Name"] == selected_recipe]

    first = matched_rows[0]
    try:
        orig_servings = float(first["Servings"])
    except (ValueError, TypeError):
        print(f"Cannot scale: Original servings ('{first.get('Servings')}') is not a valid number.")
        return

    target_input = input(f"Current servings: {orig_servings:g}. Enter desired servings: ").strip()
    try:
        new_servings = float(target_input)
        if new_servings <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid number greater than 0.")
        return

    scale_factor = new_servings / orig_servings

    print(f"\n=== {first['Recipe Name']} (Scaled to {new_servings:g} servings) ===")
    print(f"Type: {first['Type']} | Prep: {first['Prep Time']} | Cook: {first['Cook Time']}")
    print("\nScaled Ingredients:")

    for row in matched_rows:
        ingr = row.get("Ingredient", "").strip()
        if not ingr:
            continue
        amt_str = row.get("Amount", "").strip()
        meas = row.get("Measurement", "").strip()

        try:
            # Handles whole numbers, decimals, fractions ("1/2"), and mixed numbers ("1 1/2")
            orig_amt = float(sum(Fraction(part) for part in amt_str.split()))
            scaled_amt = orig_amt * scale_factor
            # Format cleanly (removes trailing .0 on whole numbers)
            formatted_amt = f"{scaled_amt:.2f}".rstrip("0").rstrip(".")
        except (ValueError, ZeroDivisionError):
            # Fallback if amount is text like "to taste" or "pinch"
            formatted_amt = amt_str

        item = " ".join(f"{formatted_amt} {meas} {ingr}".split())
        print(f"- {item}")

    print("\nInstructions:")
    for row in matched_rows:
        step = row.get("Instruction", "").strip()
        if step:
            print(f"{step}")


if __name__ == "__main__":
    while True:
        print("\n=== Recipe & Meal Planner (CSV Version) ===")
        print("1. Read a recipe")
        print("2. Create a new recipe")
        print("3. Scale recipe servings")
        print("4. Add meals to weekly calendar")
        print("5. View weekly calendar")
        print("6. View Grocery list")
        print("7. Search calendar")
        print("8. Exit")

        choice = input("Choose an option (1-8): ").strip()
        if choice == "1":
            recipes()
        elif choice == "2":
            create_recipe_prompt()
        elif choice == "3":
            scale_servings()
        elif choice == "4":
            week_day()
        elif choice == "5":
            view_calendar()
        elif choice == "6":
            view_grocery()
        elif choice == "7":
            calendar()
        elif choice == "8":
            print("Dine in Harmony!")
            break
        else:
            print("Invalid option. Please choose 1-8.")
