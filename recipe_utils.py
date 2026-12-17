"""Utility functions for the Recipe & Meal Planner."""

import json


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)

def load_meal_plan(filename):
    """Load the users weekly meal plan from JSON file"""
    with open(filename, encoding="utf-8") as file:
        return json.load(file) 

def load_grocery_list(filename):
    """Loads all the items in the grocery list JSON file"""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)

def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]

def sort_by_time(recipes):
    """Returns a new list of the recipies with shortest cook/prep time being first"""
    time_sort_recipies = sorted(recipes, key=lambda recipe: recipe["prep_time"] + recipe["cook_time"])
    return time_sort_recipies

def add_meal_to_plan(meal_plan, meal, day):
    """Adds a meal to a day in meal plan"""
    if day == "1":
        meal_plan["Sunday"].append(meal)
    elif day == "2":
        meal_plan["Monday"].append(meal)
    elif day == "3":
        meal_plan["Tuesday"].append(meal)
    elif day == "4":
        meal_plan["Wednesday"].append(meal)
    elif day == "5":
        meal_plan["Thursday"].append(meal)
    elif day == "6":
        meal_plan["Friday"].append(meal)
    elif day == "7":
        meal_plan["Saturday"].append(meal)

    return meal_plan

def save_meal_plan(meal_plan, filename):
    """save the meal plan to the file"""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(meal_plan, file, indent=4)

def remove_a_meal(meal_plan, index, day):
    """This remove a specific item from the meal plan"""
    index = index - 1
    meal = meal_plan[day].pop(index)

    return meal_plan, meal

def clear_meal_plan(meal_plan):
    """This method will clear out the entire meal plan"""
    meal_plan["Sunday"] = []
    meal_plan["Monday"] = []
    meal_plan["Tuesday"] = []
    meal_plan["Wednesday"] = []
    meal_plan["Thursday"] = []
    meal_plan["Friday"] = []
    meal_plan["Saturday"] = []

    return meal_plan

def add_item_to_grocery(grocery_list, item_name, item_price, item_qty):
    """This function will take the items name, price, and quantity and add it that item to the grocery list"""
    item = {
        "name": item_name,
        "price": item_price,
        "qty": item_qty
    }
    grocery_list.append(item)

    return grocery_list

def remove_item_from_grocery(grocery_list, index):
    """Will remove an item from the grocery list and return the new list and the removed item"""
    index -= 1
    item = grocery_list.pop(index)
    return grocery_list, item

def save_grocery_list(grocery_list, filename):
    """save the grocery list to the file"""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(grocery_list, file, indent=4)
