"""
CSSE1001 Assignment 1
Semester 1, 2023
"""

# Fill these in with your details
__author__ = "Your Name"
__email__ = "Your Email"
__date__ = "03/03/2023"

from constants import *

# Write your functions here

def num_hours() -> float:
    return "dont know yet"

def get_recipe_name(recipe: tuple[str, str]) -> str:
    return  recipe[0]

def parse_ingredient(raw_ingredient_detail: str) -> tuple[float, str, str]:
    measurement = raw_ingredient_detail.split()[0]
    unit = raw_ingredient_detail.split()[1]
    ingredient_name = raw_ingredient_detail.split()[2]
    return measurement, unit, ingredient_name

def create_recipe() -> tuple[str, str]:
    name = input("Please enter the recipe name: ")
    ingredients = []
    
    while 1:
        user_input = str(input("Please enter an ingredient: "))
        
        if user_input != "":
            ingredients.append(user_input)
        
        else: 
            ingredients_string = ",".join(ingredients)
            break
    
    recipe = (name, ingredients_string)
    return recipe

def recipe_ingredients(recipe: tuple[str, str]) -> tuple[tuple[float, str, str]]:
    ingredients = recipe[1]
    out_list = []
    new_ingredients = ingredients.split(",")
    for i in range (len(new_ingredients)):
        out_list.append(parse_ingredient(new_ingredients[i]))
    return tuple(out_list)


def add_recipe(new_recipe: tuple[str, str], recipes: list[tuple[str, str]]) -> None:
    recipes.append(new_recipe)
    return None

def find_recipe(recipe_name: str, recipes: list[tuple[str, str]]) -> tuple[str, str] | None:
    for i in range(len(recipes)):
        if recipe_name == recipes[i][0]:
            return recipes[i]
    return None

def remove_recipe(name: str, recipes: list[tuple[str, str]]) -> None:
    for i in range(len(recipes)):
        if name == recipes[i][0]:
            recipes.pop(i)
    return None

def get_ingredient_amount(ingredient: str, recipe: tuple[str, str]) -> tuple[float, str] | None:
    ingredient_str = recipe[1].split(',')
    for i in range(len(ingredient_str)):
        parse = parse_ingredient(ingredient_str[i])
        if ingredient == parse[2]:
            return (parse[0], parse[1])
    return None

def add_to_shopping_list(ingredient_details: tuple[float, str, str],
                          shopping_list: list[tuple[float, str, str] | None]) -> None:
    
    for i in range(len(shopping_list)):
        if ingredient_details[2] == shopping_list[i][2]:
            new_amount = shopping_list[i][0] + ingredient_details[0]
            new_shopping_tuple = (new_amount, ingredient_details[1], ingredient_details[2])
            shopping_list[i] = new_shopping_tuple
            return None
    
    shopping_list.append(ingredient_details)
    return None

def remove_from_shopping_list(ingredient_name: str, amount: float, shopping_list: list) -> None:

    """遍历 shopping_list
→ 找到名称相同的 tuple
→ 计算剩余数量
→ 剩余量 > 0:替换原 tuple
→ 否则：删除原 tuple
→ return"""

    for i in range(len(shopping_list)):

        if ingredient_name == shopping_list[i][2]:
            count = shopping_list[i][0]
            count = count - amount

            if count > 0:
                shopping_list[i] = (count, shopping_list[i][1], shopping_list[i][2])
            else:
                del shopping_list[i]
        return None
        


def main():
    """ Write your docstring """
    # cook book
    recipe_collection = [
        CHOCOLATE_PEANUT_BUTTER_SHAKE, 
        BROWNIE, 
        SEITAN, 
        CINNAMON_ROLLS, 
        PEANUT_BUTTER, 
        MUNG_BEAN_OMELETTE
    ]
    
    # Write the rest of your code here

if __name__ == "__main__":
    main()