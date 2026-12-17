"""Tests for the starter Recipe & Meal Planner."""

import json

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, load_grocery_list
from recipe_utils import sort_by_time, load_meal_plan, add_meal_to_plan, clear_meal_plan, remove_a_meal
from recipe_utils import add_item_to_grocery, remove_item_from_grocery


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample

def test_sort_recipes_by_time():
    #Arange 
    sample = [
            {
                "name": "Test Recipe",
                "category": "Lunch",
                "servings": 2,
                "prep_time": 5,
                "cook_time": 10,
                "ingredients": [],
            },
            {
                "name": "Test Recipe 2",
                "category": "Breakfast",
                "servings": 4,
                "prep_time": 5,
                "cook_time": 0, 
                "ingredients": [],
            },
            {
                "name": "Test Recipe 3",
                "category": "Dinner",
                "servings": 1,
                "prep_time": 15,
                "cook_time": 20, 
                "ingredients": [],
            },
            {
                "name": "Test Recipe 3",
                "category": "Breakfast",
                "servings": 4,
                "prep_time": 5,
                "cook_time": 5, 
                "ingredients": [],
            }
        ]
    expected = [
        {
            "name": "Test Recipe 2",
            "category": "Breakfast",
            "servings": 4,
            "prep_time": 5,
            "cook_time": 0, 
            "ingredients": [],
        },
        {
            "name": "Test Recipe 3",
            "category": "Breakfast",
            "servings": 4,
            "prep_time": 5,
            "cook_time": 5, 
            "ingredients": [],
        },
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        },
        {
            "name": "Test Recipe 3",
            "category": "Dinner",
            "servings": 1,
            "prep_time": 15,
            "cook_time": 20, 
            "ingredients": [],
        }
    ]

    #Act 
    new_list = sort_by_time(sample)

    #Assert
    assert new_list == expected

def test_load_meal_plan(tmp_path):
    #Arrange
    meal_plan_file = tmp_path / "meal_plan.json"
    expected_result = {
        "Sunday": [],
        "Monday": [],
        "Tuesday":[],
        "Wednesday":[],
        "Thursday":[],
        "Friday":[],
        "Saturday":[]
    }

    #Act
    meal_plan_file.write_text(json.dumps(expected_result))
    meal_plan = load_meal_plan(meal_plan_file)

    #Assert
    assert meal_plan == expected_result

def test_add_meal_plan():
    #Arrange
    meal_plan = {"Sunday": [],
                    "Monday": [],
                    "Tuesday":[],
                    "Wednesday":[],
                    "Thursday":[],
                    "Friday":[],
                    "Saturday":[]
            }
    new_meal = {
                "name": "Test Recipe 3",
                "category": "Dinner",
                "servings": 1,
                "prep_time": 15,
                "cook_time": 20, 
                "ingredients": [],
            }
    expected_plan = {
        "Sunday": [],
        "Monday": [],
        "Tuesday":[],
        "Wednesday":[],
        "Thursday":[{
                "name": "Test Recipe 3",
                "category": "Dinner",
                "servings": 1,
                "prep_time": 15,
                "cook_time": 20, 
                "ingredients": [],
            }],
        "Friday":[],
        "Saturday":[]
    }

    #Act
    meal_plan = add_meal_to_plan(meal_plan, new_meal, "5")

    #Assert
    assert meal_plan == expected_plan

def test_clear_meal_plan():
    """Test to see if the clear functionality works"""
    #Arrange
    input_plan = {
        "Sunday": [],
        "Monday": [],
        "Tuesday":[],
        "Wednesday":[],
        "Thursday":[{
                "name": "Test Recipe 3",
                "category": "Dinner",
                "servings": 1,
                "prep_time": 15,
                "cook_time": 20, 
                "ingredients": [],
            }],
        "Friday":[],
        "Saturday":[]
    }
    expected_plan = {
        "Sunday": [],
        "Monday": [],
        "Tuesday":[],
        "Wednesday":[],
        "Thursday":[],
        "Friday":[],
        "Saturday":[]
    }

    #Act
    updated_plan = clear_meal_plan(input_plan)

    #Assert
    assert updated_plan == expected_plan

def test_meal_plan_removal():
    #Arrange
    input_plan = {
        "Sunday": [],
        "Monday": [],
        "Tuesday":[],
        "Wednesday":[],
        "Thursday":[{
            "name": "Test Recipe 3",
            "category": "Dinner",
            "servings": 1,
            "prep_time": 15,
            "cook_time": 20, 
            "ingredients": [],
            }],
        "Friday":[],
        "Saturday":[]
    }
    expected_plan = {
        "Sunday": [],
        "Monday": [],
        "Tuesday":[],
        "Wednesday":[],
        "Thursday":[],
        "Friday":[],
        "Saturday":[]
    }
    expected_meal = {
            "name": "Test Recipe 3",
            "category": "Dinner",
            "servings": 1,
            "prep_time": 15,
            "cook_time": 20, 
            "ingredients": [],
        }

    #Act
    updated_plan, removed_meal = remove_a_meal(input_plan, 1, "Thursday")

    #Asseert
    assert updated_plan == expected_plan
    assert removed_meal == expected_meal

def test_load_grocery_list(tmp_path):
    #Arrange
    grocery_file = tmp_path / "grocery.json"
    grocery_file.write_text(
        json.dumps([
            {
                "name": "Steak",
                "price": 12.50,
                "qty": 4,
            }
        ]),
        encoding="utf-8",
    )

    expected_list = [
        {
            "name": "Steak",
            "price": 12.50,
            "qty": 4
        }
    ]

    #Act
    input_list = load_grocery_list(grocery_file)

    #Assert
    assert input_list == expected_list

def test_add_grocery_item():
    #Arrange 
    grocery_list = [

    ]
    input_name = "Steak"
    input_price = 12.50
    input_qty = 4
    expected_list = [
        {
            "name": "Steak",
            "price": 12.50,
            "qty": 4
        }
    ]

    #Act
    grocery_list = add_item_to_grocery(grocery_list, input_name, input_price, input_qty)

    #Assert
    assert grocery_list == expected_list

def test_remove_item():
    #Arrange
    grocery_list = [
        {
            "name": "Steak",
            "price": 12.50,
            "qty": 4
        }
    ]
    index = 1
    expected_list = [

    ]
    expected_item = {
            "name": "Steak",
            "price": 12.50,
            "qty": 4
        }

    #Act
    grocery_list, item = remove_item_from_grocery(grocery_list, index)

    #Assert
    assert grocery_list == expected_list
    assert item == expected_item