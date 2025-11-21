# insert_my_recipe.py
from firebase_admin import credentials, firestore, initialize_app
import json

SERVICE_ACCOUNT_FILE = "sva.json"

cred = credentials.Certificate(SERVICE_ACCOUNT_FILE)
initialize_app(cred)
db = firestore.client()

with open("sample_my_recipe.json", "r", encoding="utf-8") as f:
    recipe = json.load(f)

db.collection("recipes").document(recipe["recipe_id"]).set(recipe)
print("Inserted recipe:", recipe["recipe_id"])
