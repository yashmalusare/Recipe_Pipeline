# visualize.py
import pandas as pd
import matplotlib.pyplot as plt
import os

# ------------------------------
# Setup directories
# ------------------------------
PLOT_DIR = "plots"
OUT_MD = "insights.md"

os.makedirs(PLOT_DIR, exist_ok=True)

# ------------------------------
# Load CSVs
# ------------------------------
recipes = pd.read_csv("../etl/recipe.csv")
ingredients = pd.read_csv("../etl/ingredients.csv")
interactions = pd.read_csv("../etl/interactions.csv")

# ------------------------------
# Helper: save and return image path
# ------------------------------
def save_plot(fig, filename):
    path = os.path.join(PLOT_DIR, filename)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path

# ------------------------------
# Markdown Builder
# ------------------------------
md_content = [
    "# Analytics Insights with Visualizations\n",
    "These charts are automatically generated from the ETL CSV files.\n"
]


# =========================================================
# 1. Most common ingredients
# =========================================================
fig = plt.figure(figsize=(8,5))
common_ing = ingredients['name'].value_counts().head(10)
common_ing.plot(kind='bar')
plt.title("Top 10 Most Common Ingredients")
plt.xlabel("Ingredient")
plt.ylabel("Count")

img1 = save_plot(fig, "common_ingredients.png")
md_content.append("## 1. Most Common Ingredients\n")
md_content.append(f"![Most Common Ingredients]({img1})\n")


# =========================================================
# 2. Difficulty distribution
# =========================================================
fig = plt.figure(figsize=(8,5))
recipes['difficulty'].value_counts().plot(kind='bar')
plt.title("Difficulty Distribution")
plt.xlabel("Difficulty")
plt.ylabel("Count")

img2 = save_plot(fig, "difficulty_distribution.png")
md_content.append("## 2. Difficulty Distribution\n")
md_content.append(f"![Difficulty Distribution]({img2})\n")


# =========================================================
# 3. Views distribution
# =========================================================
fig = plt.figure(figsize=(8,5))
interactions['views'].plot(kind='hist', bins=20)
plt.title("Distribution of Recipe Views")
plt.xlabel("Views")
plt.ylabel("Frequency")

img3 = save_plot(fig, "views_distribution.png")
md_content.append("## 3. Views Distribution\n")
md_content.append(f"![Views Distribution]({img3})\n")


# =========================================================
# 4. Likes vs Prep Time Scatter Plot
# =========================================================
merged = recipes.merge(interactions, on="recipe_id")

fig = plt.figure(figsize=(8,5))
plt.scatter(merged["prep_time_min"], merged["likes"])
plt.title("Correlation: Prep Time vs Likes")
plt.xlabel("Prep Time (min)")
plt.ylabel("Likes")

img4 = save_plot(fig, "likes_vs_prep.png")
md_content.append("## 4. Prep Time vs Likes\n")
md_content.append(f"![Prep Time vs Likes]({img4})\n")


# =========================================================
# 5. Cook Attempts vs Views (Engagement)
# =========================================================
fig = plt.figure(figsize=(8,5))
plt.scatter(interactions["views"], interactions["cook_attempts"])
plt.title("Cook Attempts vs Views (Engagement)")
plt.xlabel("Views")
plt.ylabel("Cook Attempts")

img5 = save_plot(fig, "cook_vs_views.png")
md_content.append("## 5. Cook Attempts vs Views\n")
md_content.append(f"![Cook Attempts vs Views]({img5})\n")


# =========================================================
# 6. Average Rating distribution
# =========================================================
fig = plt.figure(figsize=(8,5))
interactions["avg_rating"].dropna().plot(kind="hist", bins=10)
plt.title("Average Rating Distribution")
plt.xlabel("Average Rating")
plt.ylabel("Frequency")

img6 = save_plot(fig, "rating_distribution.png")
md_content.append("## 6. Rating Distribution\n")
md_content.append(f"![Rating Distribution]({img6})\n")


# ------------------------------
# Write insights.md
# ------------------------------
with open(OUT_MD, "w", encoding="utf-8") as f:
    f.write("\n".join(md_content))

print("🎉 Visualizations created and added to insights.md")
