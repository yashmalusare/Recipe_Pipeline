
"""
Generates:
- 20 synthetic mixed-cuisine recipes (very detailed, machine-safe steps)
- 50 synthetic users
- 1 aggregated 'interactions' document per recipe (views, likes, cook_attempts, ratings_count, avg_rating)

If Firestore credentials are present (GOOGLE_APPLICATION_CREDENTIALS or sva.json in this folder),
the script will attempt to insert into Firestore. Otherwise it writes:
export/recipes.json, export/users.json, export/interactions.json
"""

import os
import json
import random
import uuid
from datetime import datetime, timedelta

NUM_RECIPES = 20
NUM_USERS = 50
OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'export')
SAMPLE_RECIPE_PATH = os.path.join(os.path.dirname(__file__), 'sample_my_recipe.json')

# Mixed world dish names (20)
DISHES = [
    "Classic Margherita Pizza", "Chicken Alfredo Pasta", "Vegetable Stir-Fry Noodles", "Beef Tacos",
    "Shakshuka", "Pad Thai", "Miso Ramen", "Greek Salad", "Falafel Wrap", "Spanish Tortilla",
    "Pancakes with Maple Syrup", "French Omelette", "Chicken Biryani", "Veggie Burrito", "Sushi Rolls",
    "Chocolate Brownies", "Lemon Drizzle Cake", "Masala Dosa", "Tomato Basil Soup", "Cajun Jambalaya"
]

ING_POOL = [
    "Rice", "Rice flour", "Wheat flour", "All-purpose flour", "Olive oil", "Butter", "Milk",
    "Eggs", "Chicken", "Beef", "Pork", "Onion", "Garlic", "Tomato", "Bell pepper", "Coriander",
    "Cumin", "Turmeric", "Chili powder", "Soy sauce", "Fish sauce", "Noodles", "Pasta", "Cheese",
    "Basil", "Oregano", "Sugar", "Salt", "Lemon", "Coconut milk", "Ginger", "Vinegar", "Jaggery",
    "Coconut", "Ghee", "Cream", "Cinnamon", "Cardamom"
]

UTENSIL_HINTS = [
    ("non-stick frying pan", "24 cm"),
    ("saucepan", "2 L"),
    ("large kadhai", "3 L"),
    ("mixing bowl", "2 L"),
    ("steamer pot", "3 L"),
    ("baking tray", "30x20 cm"),
    ("sheet pan", "30x20 cm"),
    ("measuring cup", "250 ml"),
    ("wooden spatula", "medium"),
    ("silicone spatula", "medium")
]

DIFFICULTIES = ["Easy", "Medium", "Hard"]
TAGS_POOL = ["vegetarian", "spicy", "dessert", "quick", "comfort", "breakfast", "lunch", "dinner", "international"]

def now_iso():
    return datetime.utcnow().isoformat() + 'Z'

def gen_user(i):
    return {
        "user_id": f"user_{i+1}",
        "name": f"Synthetic User {i+1}",
        "email": f"user{i+1}@example.com",
        "joined_at": (datetime.utcnow() - timedelta(days=random.randint(0, 365))).isoformat() + 'Z'
    }

def random_ingredients():
    k = random.randint(4, 8)
    items = random.sample(ING_POOL, k)
    out = []
    for idx, n in enumerate(items):
        qty = random.choice(['0.5','1','1.5','2','3','100'])
        unit = random.choice(['cup','tbsp','tsp','pcs','g','ml'])
        if qty == '100' and unit != 'g':
            unit = 'g'
        out.append({
            "ingredient_id": str(uuid.uuid4()),
            "name": n,
            "quantity": qty,
            "unit": unit
        })
    return out

def gen_machine_safe_step(i, total, action_hint=None):
    utensil, size = random.choice(UTENSIL_HINTS)
    flame = random.choice(["LOW", "MEDIUM", "HIGH"])
    lines = []
    # Build varied step texts based on position
    if i == 1:
        lines.append(f"Place the {utensil} ({size}) on the stove and center it. Turn gas to {flame} flame and wait 20 seconds.")
        lines.append("Measure listed ingredients using measuring cups and keep them in order on the counter.")
    elif i == total:
        lines.append("Turn off the gas. Wait 30 seconds then remove the utensil using heat-resistant gloves.")
        lines.append("Transfer finished food to a clean serving plate placed 30 cm away from the stove.")
        lines.append("Let cool for 1-3 minutes before serving.")
    else:
        if action_hint == "bake":
            lines.append("Preheat oven to 180°C. Line the baking tray with parchment paper.")
            lines.append("Place the tray in the center rack and bake for stated minutes. Use a toothpick test to verify doneness.")
        elif action_hint == "steam":
            lines.append("Add 1–1.5 cups water to steamer base. Place items on steamer plate with spacing and close lid.")
            lines.append(f"Steam on {flame} flame for the specified time then turn off gas and wait 60 seconds before opening.")
        else:
            lines.append(f"Add ingredients to the {utensil}. {action_hint or 'Stir or cook'} using a wooden or silicone spatula.")
            lines.append(f"Maintain {flame} flame and stir in clockwise motions for 20–60 seconds. Check texture every 30 seconds.")
    micro_check = random.choice([
        "Micro-check: mixture should be homogenous and free of dry lumps.",
        "Micro-check: if mixture reduces too quickly, add 1 tbsp water and reduce flame to LOW.",
        "Micro-check: test a small sample for doneness before proceeding."
    ])
    text = " ".join(lines) + " " + micro_check
    return {"step_no": i, "text": text, "estimated_min": random.randint(1,12)}

def generate_steps_for_dish(n=None, style_hint=None):
    n = n or random.randint(6, 10)
    steps = []
    for i in range(1, n+1):
        hint = None
        if "cake" in (style_hint or "").lower() or "brownie" in (style_hint or "").lower():
            if i == 2:
                hint = "mixing/baking"
            if i == n:
                hint = "bake"
        if "steamed" in (style_hint or "").lower() or "dumpling" in (style_hint or "").lower():
            if i >= n-2:
                hint = "steam"
        steps.append(gen_machine_safe_step(i, n, hint))
    return steps

def generate_recipe(i, users):
    dish = DISHES[i % len(DISHES)]
    rid = f"syn_rec_{i+1}"
    ingredients = random_ingredients()
    steps = generate_steps_for_dish(style_hint=dish)
    prep_sum = sum(s['estimated_min'] for s in steps)
    return {
        "recipe_id": rid,
        "title": dish,
        "description": f"{dish} — auto-generated detailed recipe for testing.",
        "servings": random.randint(1,6),
        "prep_time_min": max(5, prep_sum // 3),
        "cook_time_min": max(5, prep_sum // 2),
        "difficulty": random.choice(DIFFICULTIES),
        "ingredients": ingredients,
        "steps": steps,
        "tags": random.sample(TAGS_POOL, random.randint(1,3)),
        "created_at": (datetime.utcnow() - timedelta(days=random.randint(0,365))).isoformat() + 'Z',
        "author_id": random.choice(users)['user_id']
    }

def gen_aggregated_interaction(recipe_id):
    views = random.randint(20, 500)
    likes = random.randint(0, max(1, views//6))
    cook_attempts = random.randint(0, max(1, likes//2))
    ratings_count = random.randint(0, max(1, cook_attempts + likes//4))
    if ratings_count == 0:
        avg_rating = None
    else:
        samples = [round(random.uniform(3.5,4.8),1) for _ in range(ratings_count)]
        avg_rating = round(sum(samples)/len(samples),2)
    return {
        "recipe_id": recipe_id,
        "views": views,
        "likes": likes,
        "cook_attempts": cook_attempts,
        "ratings_count": ratings_count,
        "avg_rating": avg_rating
    }

def write_exports(recipes, users, interactions):
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, 'recipes.json'), 'w', encoding='utf-8') as f:
        json.dump(recipes, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT_DIR, 'users.json'), 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT_DIR, 'interactions.json'), 'w', encoding='utf-8') as f:
        json.dump(interactions, f, indent=2, ensure_ascii=False)
    print(f"Wrote exports to {OUT_DIR}")

def try_insert_firestore(recipes, users, interactions):
    try:
        from firebase_admin import credentials, firestore, initialize_app
    except Exception as e:
        print("firebase_admin not available:", e)
        return False

    svc = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS', None)
    fallback = os.path.join(os.path.dirname(__file__), 'sva.json')
    if not svc and os.path.exists(fallback):
        svc = fallback
    if not svc or not os.path.exists(svc):
        print("No service account found. Skipping Firestore insert.")
        return False

    try:
        cred = credentials.Certificate(svc)
        initialize_app(cred)
        db = firestore.client()
        for u in users:
            db.collection('users').document(u['user_id']).set(u)
        for r in recipes:
            db.collection('recipes').document(r['recipe_id']).set(r)
        for it in interactions:
            db.collection('interactions').document(it['recipe_id']).set(it)
        print("Inserted synthetic mixed-cuisine data into Firestore.")
        return True
    except Exception as e:
        print("Failed to insert into Firestore:", e)
        return False

def main():
    users = [gen_user(i) for i in range(NUM_USERS)]
    recipes = []
    interactions = []
    for i in range(NUM_RECIPES):
        rec = generate_recipe(i, users)
        recipes.append(rec)
        interactions.append(gen_aggregated_interaction(rec['recipe_id']))

    # Include candidate recipe if exists
    try:
        if os.path.exists(SAMPLE_RECIPE_PATH):
            with open(SAMPLE_RECIPE_PATH, 'r', encoding='utf-8') as f:
                my_recipe = json.load(f)
            recipes.insert(0, my_recipe)
            interactions.insert(0, gen_aggregated_interaction(my_recipe['recipe_id']))
            print("Included candidate recipe.")
    except Exception as e:
        print("Could not include candidate recipe:", e)

    inserted = try_insert_firestore(recipes, users, interactions)
    if not inserted:
        write_exports(recipes, users, interactions)

if __name__ == "__main__":
    main()
