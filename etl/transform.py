# transform.py (AGGREGATED VERSION)
import os
import json
import csv
import uuid

EXPORT_DIR = "export"
OUT_DIR = "etl"

os.makedirs(OUT_DIR, exist_ok=True)

# --- Helper Loader ---
def load_json(filename):
    path = os.path.join(EXPORT_DIR, filename)
    if not os.path.exists(path):
        print(f"WARNING: {filename} missing in export/")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ---------------- LOAD EXPORTED FILES ----------------
recipes = load_json("recipes.json")
users = load_json("users.json")        # not used in CSVs but needed for analytics
interactions = load_json("interactions.json")  # <-- aggregated


# ======================================================
#                  recipe.csv
# ======================================================
with open(os.path.join(OUT_DIR, "recipe.csv"), "w", newline="", encoding="utf-8") as f:
    fields = [
        "recipe_id", "title", "description", "servings",
        "prep_time_min", "cook_time_min",
        "difficulty", "tags", "author_id", "created_at"
    ]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for r in recipes:
        recipe_id = r.get("recipe_id") or str(uuid.uuid4())
        writer.writerow({
            "recipe_id": recipe_id,
            "title": r.get("title", ""),
            "description": r.get("description", ""),
            "servings": r.get("servings", ""),
            "prep_time_min": r.get("prep_time_min", ""),
            "cook_time_min": r.get("cook_time_min", ""),
            "difficulty": r.get("difficulty", ""),
            "tags": "|".join(r.get("tags", [])),
            "author_id": r.get("author_id", ""),
            "created_at": r.get("created_at", "")
        })

print("✔ recipe.csv generated")


# ======================================================
#                ingredients.csv
# ======================================================
with open(os.path.join(OUT_DIR, "ingredients.csv"), "w", newline="", encoding="utf-8") as f:
    fields = ["ingredient_id", "recipe_id", "name", "quantity", "unit"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for r in recipes:
        rid = r.get("recipe_id")
        for ing in r.get("ingredients", []):
            writer.writerow({
                "ingredient_id": ing.get("ingredient_id") or str(uuid.uuid4()),
                "recipe_id": rid,
                "name": ing.get("name", ""),
                "quantity": ing.get("quantity", ""),
                "unit": ing.get("unit", "")
            })

print("✔ ingredients.csv generated")


# ======================================================
#                steps.csv
# ======================================================
with open(os.path.join(OUT_DIR, "steps.csv"), "w", newline="", encoding="utf-8") as f:
    fields = ["step_id", "recipe_id", "step_no", "text", "estimated_min"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for r in recipes:
        rid = r.get("recipe_id")
        for st in r.get("steps", []):
            writer.writerow({
                "step_id": str(uuid.uuid4()),
                "recipe_id": rid,
                "step_no": st.get("step_no", ""),
                "text": st.get("text", ""),
                "estimated_min": st.get("estimated_min", "")
            })

print("✔ steps.csv generated")


# ======================================================
#           interactions.csv (AGGREGATED!)
# ======================================================
with open(os.path.join(OUT_DIR, "interactions.csv"), "w", newline="", encoding="utf-8") as f:
    fields = [
        "recipe_id", "views", "likes",
        "cook_attempts", "ratings_count", "avg_rating"
    ]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for it in interactions:
        writer.writerow({
            "recipe_id": it.get("recipe_id", ""),
            "views": it.get("views", 0),
            "likes": it.get("likes", 0),
            "cook_attempts": it.get("cook_attempts", 0),
            "ratings_count": it.get("ratings_count", 0),
            "avg_rating": it.get("avg_rating", "")
        })

print("✔ interactions.csv generated")

print("🎉 ETL COMPLETE — All CSVs generated successfully in /etl")
