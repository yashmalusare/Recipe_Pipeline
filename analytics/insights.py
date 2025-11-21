# insights.py
import pandas as pd

# Load ETL output CSVs
recipes = pd.read_csv("../etl/recipe.csv")
ingredients = pd.read_csv("../etl/ingredients.csv")
steps = pd.read_csv("../etl/steps.csv")
interactions = pd.read_csv("../etl/interactions.csv")

out_md = []

def add(title, content):
    out_md.append(f"## {title}\n{content}\n")

# ----------------------------------------------------
# 1. Most common ingredients
# ----------------------------------------------------
common_ing = (
    ingredients.groupby("name")["recipe_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

add("1. Most common ingredients", common_ing.to_markdown())

# ----------------------------------------------------
# 2. Average preparation time
# ----------------------------------------------------
avg_prep = recipes["prep_time_min"].mean()
add("2. Average preparation time", f"**Average prep time:** {avg_prep:.2f} minutes")

# ----------------------------------------------------
# 3. Difficulty distribution
# ----------------------------------------------------
difficulty_dist = recipes["difficulty"].value_counts()
add("3. Difficulty distribution", difficulty_dist.to_markdown())

# ----------------------------------------------------
# 4. Correlation: prep time vs likes
# ----------------------------------------------------
merged = recipes.merge(interactions, on="recipe_id", how="left")
correlation = merged["prep_time_min"].corr(merged["likes"])
add("4. Correlation between prep time and likes", f"**Correlation:** {correlation:.4f}")

# ----------------------------------------------------
# 5. Most viewed recipes
# ----------------------------------------------------
top_views = (
    interactions.sort_values("views", ascending=False)
    .head(10)[["recipe_id", "views"]]
)
add("5. Most frequently viewed recipes", top_views.to_markdown())

# ----------------------------------------------------
# 6. Ingredients associated with high engagement
# ----------------------------------------------------
merged["engagement"] = merged["views"] + merged["likes"] + merged["cook_attempts"]
top_engaged = merged.nlargest(5, "engagement")["recipe_id"]

eng_ings = ingredients[ingredients["recipe_id"].isin(top_engaged)]
top_ing_eng = eng_ings["name"].value_counts().head(10)

add("6. Ingredients linked with high engagement", top_ing_eng.to_markdown())

# ----------------------------------------------------
# 7. Average rating by difficulty
# ----------------------------------------------------
rating_by_difficulty = (
    merged.groupby("difficulty")["avg_rating"]
    .mean()
    .round(2)
)
add("7. Avg rating per difficulty level", rating_by_difficulty.to_markdown())

# ----------------------------------------------------
# 8. Steps count distribution
# ----------------------------------------------------
step_count = steps.groupby("recipe_id")["step_no"].count()
add("8. Steps count distribution", step_count.describe().to_markdown())

# ----------------------------------------------------
# 9. Top-rated recipes
# ----------------------------------------------------
top_rated = merged.sort_values("avg_rating", ascending=False).head(10)[
    ["recipe_id", "avg_rating"]
]
add("9. Top-rated recipes", top_rated.to_markdown())

# ----------------------------------------------------
# 10. Recipes with highest cook attempts
# ----------------------------------------------------
top_attempts = interactions.sort_values("cook_attempts", ascending=False).head(10)[
    ["recipe_id", "cook_attempts"]
]
add("10. Recipes with highest cook attempts", top_attempts.to_markdown())

# Save analytics to insights.md
with open("insights.md", "w", encoding="utf-8") as f:
    f.write("\n\n".join(out_md))

print("✔ Analytics complete — insights.md generated")
