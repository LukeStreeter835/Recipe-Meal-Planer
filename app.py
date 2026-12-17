"""CPS 310 Recipe & Meal Planner starter application."""

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, sort_by_time, load_meal_plan
from recipe_utils import add_meal_to_plan, save_meal_plan, remove_a_meal,clear_meal_plan, load_grocery_list, add_item_to_grocery
from recipe_utils import save_grocery_list, remove_item_from_grocery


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

def show_meal_plan_day(meal_plan, day):
    """displays all the meals in a day's plan"""

    print(f"Meals for {day}:")
    index = 1
    for meal in meal_plan[day]:
        print(f"{index}. {meal["name"]}")
        index += 1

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

def confirm_clear(meal_plan):
    """This method will clear out the entire meal plan"""
    if are_you_sure():
        meal_plan = clear_meal_plan(meal_plan)

    return meal_plan;

def get_item_to_remove(meal_plan):
    """This will get the proper data needed to remove an item from the meal plan"""
    show_meal_plan(meal_plan)
    day = input("What day do you want to remove a meal? ")

    if day.lower() == "sunday":
        day = "Sunday"
        show_meal_plan_day(meal_plan, "Sunday")
    elif day.lower() == "monday":
        day = "Monday"
        show_meal_plan_day(meal_plan, "Monday")
    elif day.lower() == "tuesday":
        day = "Tuesday"
        show_meal_plan_day(meal_plan, "Tuesday")
    elif day.lower() == "wednesday":
        day = "Wednesday"
        show_meal_plan_day(meal_plan, "Wednesday")
    elif day.lower() == "thursday":
        day = "Thursday"
        show_meal_plan_day(meal_plan, "Thursday")
    elif day.lower() == "friday":
        day = "Friday"
        show_meal_plan_day(meal_plan, "Friday")
    elif day.lower() == "saturday":
        day = "Saturday"
        show_meal_plan_day(meal_plan, "Saturday")
    else:
        print("No day selected")
        return meal_plan

    index = input("What item would you like to remove? ")

    try:
        if int(index) <= len(meal_plan[day]):
            meal_plan, meal = remove_a_meal(meal_plan, int(index), day)
            print(f"{meal["name"]} was succsesfully removed from {day}")
        else:
            print("Index entered was out of bounds. ")
    except ValueError:
        print("value entered was not a number.")
    
    return meal_plan


        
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

def get_item_to_add(grocery_list):
    item_name = input("What is the name of the item your adding? ")

    price_input = input("What is the price of the item your adding? ")
    try:
        item_price = round(float(price_input), 2)
    except ValueError:
        print("Price input was not a number")
        return grocery_list

    qty_input = input("How many do you plan to buy? ")
    try:
        item_qty = int(qty_input)
    except ValueError:
        print("Quantity entered was not a whole number")
        return grocery_list

    grocery_list = add_item_to_grocery(grocery_list, item_name, item_price, item_qty)
    print("Item add succsesfully! ")
    return grocery_list

def show_grocery_list(grocery_list):
    print("Grocery List: ")
    total_cost = 0
    index = 1
    for item in grocery_list:
        print(f"\t{index}. Name: {item["name"]}, Price: ${item["price"]:.2f}, Qty:{item["qty"]}")
        index += 1
        total_cost += (item["price"] * item["qty"])

    print("-------------------------------------------------------")
    print(f"Total Cost: ${total_cost:.2f}")

def get_item_to_remove_grocery(grocery_list):
    index = 1
    for item in grocery_list:
        print(f"{index}. Name: {item["name"]}, Price: ${item["price"]:.2f}, Qty:{item["qty"]}")
        index += 1

    input_choice = input("What item do you want to remove? ")
    try:
        if int(input_choice) <= len(grocery_list) and int(input_choice) > 0:
            grocery_list, item = remove_item_from_grocery(grocery_list, int(input_choice))
            print(f"{item["name"]} was removed.")
        else:
            print("Number entered was not in bounds of list")
    except ValueError:
        print("Input was not a number, selcet item by order on list")

    return grocery_list

def main():
    """Run the starter Recipe & Meal Planner."""
    config = load_config("config.json")
    recipes = load_recipes(config["recipe_file"])
    meal_plan = load_meal_plan(config["meal_plan_file"])
    grocery_list = load_grocery_list(config["grocery_list_file"])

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
        print("9. Remove item from meal plan")
        print("10. Add item to grocery list")
        print("11. View grocery list")
        print("12. Remove item from grocery list")
        print("13. Exit")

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
            meal_plan = get_item_to_remove(meal_plan)
            save_meal_plan(meal_plan, config["meal_plan_file"])
        elif choice == "10": 
            grocery_list = get_item_to_add(grocery_list)
            save_grocery_list(grocery_list, config["grocery_list_file"])
        elif choice == "11":
            show_grocery_list(grocery_list)
        elif choice == "12":
            grocery_list = get_item_to_remove_grocery(grocery_list)
            save_grocery_list(grocery_list, config["grocery_list_file"])
        elif choice == "13":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-13.")


if __name__ == "__main__":
    main()
