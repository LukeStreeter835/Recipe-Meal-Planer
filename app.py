"""CPS 310 Recipe & Meal Planner starter application."""

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, sort_by_time, load_meal_plan, add_meal_to_plan, save_meal_plan


def display_recipe(recipe):
    """Display one recipe in a readable format."""
    print(f"\n{recipe['name']}")
    print("-" * len(recipe["name"]))
    print(f"Category: {recipe['category']}")
    print(f"Servings: {recipe['servings']}")
    print(f"Prep time: {recipe['prep_time']} minutes")
    print(f"Cook time: {recipe['cook_time']} minutes")
    print("Ingredients:")
    for ingredient in recipe["ingredients"]:
        print(f"- {ingredient['quantity']} {ingredient['unit']} {ingredient['name']}")

def are_you_sure():
    """This method will make sure the user is sure if they want to do a action"""
    yes_or_no = input("Are you sure? (y/n) ")
    if yes_or_no.lower() == "y":
        return True
    elif yes_or_no.lower() == "n":
        return False
    else:
        print("Invalid Selection")
        return False


def list_recipes(recipes):
    """Display a numbered list of recipe names."""
    if not recipes:
        print("\nNo recipes found.")
        return

    print("\nRecipes")
    print("-------")
    for index, recipe in enumerate(recipes, start=1):
        print(f"{index}. {recipe['name']} ({recipe['category']})")

def list_recipes_with_time(recipes):
    """Display a numbered list of recipe names."""
    if not recipes:
        print("\nNo recipes found.")
        return
    
    print("\nRecipes")
    print("-------")
    for index, recipe in enumerate(recipes, start=1):
        print(f"{index}. {recipe['name']}, Prep time: {recipe["prep_time"]} Cook time: {recipe["cook_time"]} ({recipe['category']})")

def show_meal_plan(meal_plan):
    if not meal_plan:
        print("\nNo meal plan found")
        return

    print("\nMeal Plan")
    print("-------")
    for day in meal_plan:
        print(f"\n{day}:")
        for meal in meal_plan[day]:
            #display_recipe(meal)
            print(f"{meal["name"]}")

def get_meal_to_add(recipes, meal_plan):
    """Add a meal from list into a day in meal plan"""

    day_choice = input("\nWhat day are you adding a meal?" \
    "\n1.Sunday\n2.Monday\n3.Tuesday\n4.Wednesday\n5.Thursday\n6.Friday\n7.Saturday\n")

    if day_choice != "1" and day_choice != "2" and day_choice != "3" and day_choice != "4" and day_choice != "5" and day_choice != "6" and day_choice != "7":
        print("\nInvalid day of week, please choose day based on order in list (1-7).")
        return meal_plan

    list_recipes(recipes)
    meal_choice = input("\n---------------\nPlease choose a meal to add: ")

    if not meal_choice.isdigit():
        print("Input given was not a number, please select meal by order in list.")
    elif int(meal_choice) < 0 or int(meal_choice) > len(recipes):
        print("Input was outsude of range of listed meals. Please select a meal on the list to add.") 
    else:
        meal_plan = add_meal_to_plan(meal_plan, recipes[int(meal_choice) - 1],day_choice)
        print("Meal added succsessfully\n")   

    return meal_plan 

def clear_meal_plan(meal_plan):
    """This method will clear out the entire meal plan"""
    if are_you_sure():
        meal_plan["Sunday"] = []
        meal_plan["Monday"] = []
        meal_plan["Tuesday"] = []
        meal_plan["Wednesday"] = []
        meal_plan["Thursday"] = []
        meal_plan["Friday"] = []
        meal_plan["Saturday"] = []

    return meal_plan;

def choose_recipe(recipes):
    """Prompt the user to select and view a recipe."""
    list_recipes(recipes)
    if not recipes:
        return

    try:
        selection = int(input("\nEnter recipe number: "))
    except ValueError:
        print("Invalid selection.")
        return

    if selection < 1 or selection > len(recipes):
        print("Invalid selection.")
        return

    display_recipe(recipes[selection - 1])


def main():
    """Run the starter Recipe & Meal Planner."""
    config = load_config("config.json")
    recipes = load_recipes(config["recipe_file"])
    meal_plan = load_meal_plan(config["meal_plan_file"])

    while True:
        print(f"\n{config['app_title']}")
        print("=" * len(config["app_title"]))
        print("1. List all recipes")
        print("2. Search recipes by name")
        print("3. Filter recipes by category")
        print("4. View recipe details")
        print("5. Sort recipes by time")
        print("6. View this week's meal plan")
        print("7. Add meal to meal plan")
        print("8. Clear out meal plan")
        print("9. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            list_recipes(recipes)
        elif choice == "2":
            term = input("Enter recipe name: ").strip()
            list_recipes(search_by_name(recipes, term))
        elif choice == "3":
            category = input("Enter category: ").strip()
            list_recipes(filter_by_category(recipes, category))
        elif choice == "4":
            choose_recipe(recipes)
        elif choice == "5":
            sorted_recipes = sort_by_time(recipes)
            list_recipes_with_time(sorted_recipes)
        elif choice == "6":
            show_meal_plan(meal_plan)
        elif choice == "7":
            meal_plan = get_meal_to_add(recipes, meal_plan)
            save_meal_plan(meal_plan, config["meal_plan_file"])
        elif choice == "8":
            clear_meal_plan(meal_plan)
            save_meal_plan(meal_plan, config["meal_plan_file"])
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-9.")


if __name__ == "__main__":
    main()
