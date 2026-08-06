from typing import Literal
from random import randint, random

from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, Query

router = APIRouter(
    prefix="/recipes",
    tags=["Recipes"]
)


# База данных

class Recipe(BaseModel):
    id: int
    title: str
    slug: str
    cuisine: str
    difficulty: Literal["easy", "medium", "hard"]
    cooking_time: int
    servings: int
    calories_per_serving: int
    ingredients: list[str]
    is_vegetarian: bool
    rating: float


RECIPES: list[Recipe] = [
    Recipe(**{
        "id": 1,
        "title": "Паста Карбонара",
        "slug": "pasta-carbonara",
        "cuisine": "italian",
        "difficulty": "easy",
        "cooking_time": 30,
        "servings": 2,
        "calories_per_serving": 620,
        "ingredients": ["спагетти", "бекон", "яйца", "пармезан", "черный перец"],
        "is_vegetarian": False,
        "rating": 4.8,
    }),
    Recipe(**{
        "id": 2,
        "title": "Суши Калифорния",
        "slug": "california-roll",
        "cuisine": "japanese",
        "difficulty": "hard",
        "cooking_time": 60,
        "servings": 4,
        "calories_per_serving": 320,
        "ingredients": ["рис для суши", "нори", "крабовые палочки", "авокадо", "огурец", "рисовый уксус"],
        "is_vegetarian": False,
        "rating": 4.6,
    }),
    Recipe(**{
        "id": 3,
        "title": "Хачапури по-аджарски",
        "slug": "khachapuri-adjaruli",
        "cuisine": "georgian",
        "difficulty": "medium",
        "cooking_time": 90,
        "servings": 4,
        "calories_per_serving": 540,
        "ingredients": ["мука", "дрожжи", "сулугуни", "яйцо", "сливочное масло", "молоко"],
        "is_vegetarian": True,
        "rating": 4.9,
    }),
    Recipe(**{
        "id": 4,
        "title": "Тако с говядиной",
        "slug": "beef-tacos",
        "cuisine": "mexican",
        "difficulty": "easy",
        "cooking_time": 25,
        "servings": 3,
        "calories_per_serving": 410,
        "ingredients": ["кукурузные тортильи", "говяжий фарш", "лук", "томаты", "сыр чеддер", "кинза", "лайм"],
        "is_vegetarian": False,
        "rating": 4.5,
    }),
    Recipe(**{
        "id": 5,
        "title": "Рататуй",
        "slug": "ratatouille",
        "cuisine": "french",
        "difficulty": "medium",
        "cooking_time": 75,
        "servings": 4,
        "calories_per_serving": 180,
        "ingredients": ["баклажан", "цукини", "болгарский перец", "томаты", "чеснок", "тимьян", "оливковое масло"],
        "is_vegetarian": True,
        "rating": 4.4,
    }),
    Recipe(**{
        "id": 6,
        "title": "Курица Тикка Масала",
        "slug": "chicken-tikka-masala",
        "cuisine": "indian",
        "difficulty": "medium",
        "cooking_time": 50,
        "servings": 4,
        "calories_per_serving": 480,
        "ingredients": ["куриное филе", "йогурт", "томатное пюре", "сливки", "гарам масала", "имбирь", "чеснок"],
        "is_vegetarian": False,
        "rating": 4.7,
    }),
    Recipe(**{
        "id": 7,
        "title": "Пад Тай",
        "slug": "pad-thai",
        "cuisine": "thai",
        "difficulty": "medium",
        "cooking_time": 35,
        "servings": 2,
        "calories_per_serving": 450,
        "ingredients": ["рисовая лапша", "креветки", "яйцо", "арахис", "соус тамаринд", "ростки сои", "лайм"],
        "is_vegetarian": False,
        "rating": 4.6,
    }),
    Recipe(**{
        "id": 8,
        "title": "Кунг Пао с курицей",
        "slug": "kung-pao-chicken",
        "cuisine": "chinese",
        "difficulty": "medium",
        "cooking_time": 40,
        "servings": 3,
        "calories_per_serving": 390,
        "ingredients": ["куриное филе", "арахис", "сладкий перец", "сушеный чили", "соевый соус", "чеснок", "имбирь"],
        "is_vegetarian": False,
        "rating": 4.5,
    }),
    Recipe(**{
        "id": 9,
        "title": "Греческий салат",
        "slug": "greek-salad",
        "cuisine": "greek",
        "difficulty": "easy",
        "cooking_time": 15,
        "servings": 2,
        "calories_per_serving": 220,
        "ingredients": ["огурцы", "томаты", "красный лук", "оливки", "сыр фета", "оливковое масло", "орегано"],
        "is_vegetarian": True,
        "rating": 4.3,
    }),
    Recipe(**{
        "id": 10,
        "title": "Борщ украинский",
        "slug": "ukrainian-borscht",
        "cuisine": "ukrainian",
        "difficulty": "hard",
        "cooking_time": 120,
        "servings": 6,
        "calories_per_serving": 260,
        "ingredients": ["свекла", "капуста", "картофель", "морковь", "говядина", "томатная паста", "чеснок", "сметана"],
        "is_vegetarian": False,
        "rating": 4.8,
    }),
    Recipe(**{
        "id": 9,
        "title": "салат",
        "slug": "gralad",
        "cuisine": "greek",
        "difficulty": "easy",
        "cooking_time": 15,
        "servings": 2,
        "calories_per_serving": 220,
        "ingredients": ["огурцы", "томаты", "красный лук", "оливки", "сыр фета", "оливковое масло", "орегано"],
        "is_vegetarian": True,
        "rating": 4.3,
    }),

]




class RecipeBrief(BaseModel):
    id: int
    title: str
    slug: str
    cuisine: str
    difficulty: Literal["easy", "medium", "hard"]
    cooking_time: int
    is_vegetarian: bool
    rating: float

class RecipeDetail(RecipeBrief):
    servings: int
    calories_per_serving: int
    ingredients: list[str]

class RecipeStats(BaseModel):
    total: int
    by_cuisine: dict
    by_difficulty: dict
    vegetarian_count: int
    average_rating: float
    fastest_recipe: str
    slowest_recipe: str

@router.get("/", response_model=list[RecipeBrief])
async def get_recipes(
        cuisine: str | None = None,
        difficulty: Literal["easy", "medium", "hard"] | None = None,
        is_vegetarian: bool | None = None,
        max_time: int | None = None,
        sort_by: Literal["rating", "cooking_time", "calories"] = "rating"
):
    result = RECIPES

    if cuisine is not None:
        result = [x for x in result if x.cuisine == cuisine]
    if difficulty is not None:
        result = [x for x in result if x.difficulty == difficulty]
    if is_vegetarian is not None:
        result = [x for x in result if x.is_vegetarian == is_vegetarian]
    if max_time is not None:
        result = [x for x in result if x.cooking_time <= max_time]

    sort_by = "calories_per_serving" if sort_by == "calories_per_serving" else sort_by
    result = sorted(result, key=lambda x: getattr(x, sort_by), reverse=(sort_by == "rating"))

    return result


@router.get("/stats", response_model=RecipeStats)
async def get_recipes_stats():
    recipes = RECIPES
    total = len(recipes)
    by_cuisine = {}
    for x in recipes:
        if x.cuisine in by_cuisine:
            by_cuisine[x.cuisine] += 1
        else:
            by_cuisine[x.cuisine] = 1
    by_difficulty = {}
    for x in recipes:
        if x.difficulty in by_difficulty:
            by_difficulty[x.difficulty] += 1
        else:
            by_difficulty[x.difficulty] = 1
    vegetarian_count = len([x for x in recipes if x.is_vegetarian == True])
    ratings = []
    for x in recipes:
        ratings.append(x.rating)
    average_rating = sum(ratings) / len(ratings)
    fastest_recipe = min(RECIPES, key=lambda r: r.cooking_time)
    slowest_recipe = max(RECIPES, key=lambda r: r.cooking_time)

    result = {
        "total": total,
        "by_cuisine": by_cuisine,
        "by_difficulty": by_difficulty,
        "vegetarian_count": vegetarian_count,
        "average_rating": average_rating,
        "fastest_recipe": fastest_recipe.title,
        "slowest_recipe": slowest_recipe.title
    }

    return result



@router.get("/by-ingredients", response_model=list[RecipeBrief])
async def get_recipes_by_ingredients(
        ingredients: list[str] = Query(default=[])
):
    recipes = RECIPES

    if ingredients:
        new_recipes = [
            recipe for recipe in recipes
            if all(i.lower() in recipe.ingredients for i in ingredients)
        ]
        return new_recipes
    else:
        return recipes


@router.get("/random", response_model=RecipeDetail)
async def get_random_recipe(
        cuisine: str | None = None,
        is_vegetarian: bool | None = None,
):
    result = RECIPES


    if cuisine is not None:
        result = [x for x in result if x.cuisine == cuisine]
    if is_vegetarian is not None:
        result = [x for x in result if x.is_vegetarian == is_vegetarian]

    random_id = randint(0, len(result)-1)

    return result[random_id]

@router.get("/{slug}", response_model=RecipeDetail)
async def get_recipe(slug: str):
    result = RECIPES

    recipe = next((x for x in result if x.slug == slug), None)

    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")

    return result

@router.get("/{slug}/similar", response_model=list[RecipeBrief])
async def get_similar_recipe(slug: str):

    recipes = RECIPES

    recipe = next((x for x in recipes if x.slug == slug), None)

    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    else:
        new_recipes = [x for x in recipes if x.slug != recipe.slug and x.cuisine == recipe.cuisine]
        result = random.sample(new_recipes, min(3,len(new_recipes)))
        return result



@router.get("/{slug}/scale")
async def get_recipe_scale(
        slug: str,
        servings: int = Query(1, gt=0)
):
    result = RECIPES

    recipe = next((x for x in result if x.slug == slug), None)

    if recipe is None:
        raise  HTTPException(status_code=404, detail="Recipe not found")
    else:
        calories = recipe.calories_per_serving * servings
        return {'calories': calories}






