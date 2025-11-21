# validator.py
import json
import os

EXPORT_DIR = "../export"
REPORT_PATH = "validator_report.json"

# Load JSON safely
def load_json(filename):
    path = os.path.join(EXPORT_DIR, filename)
    if not os.path.exists(path):
        print(f"WARNING: {filename} missing — cannot validate.")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# ----------------------------------------------------
# VALIDATION RULES
# ----------------------------------------------------

VALID_DIFFICULTIES = {"Easy", "Medium", "Hard"}

def validate_recipes(recipes):
    valid = []
    invalid = []

    for r in recipes:
        errors = []

        if not r.get("recipe_id"):
            errors.append("missing recipe_id")

        if not r.get("title"):
            errors.append("missing title")

        if r.get("prep_time_min", 0) < 0:
            errors.append("prep_time_min negative")

        if r.get("cook_time_min", 0) < 0:
            errors.append("cook_time_min negative")

        if r.get("difficulty") not in VALID_DIFFICULTIES:
            errors.append(f"invalid difficulty '{r.get('difficulty')}'")

        if not r.get("ingredients"):
            errors.append("ingredients array empty")

        if not r.get("steps"):
            errors.append("steps array empty")

        if errors:
            invalid.append({"recipe_id": r.get("recipe_id", "?"), "errors": errors})
        else:
            valid.append(r["recipe_id"])

    return valid, invalid


def validate_ingredients(recipes):
    valid = []
    invalid = []

    for r in recipes:
        rid = r.get("recipe_id", "?")

        for ing in r.get("ingredients", []):
            errors = []

            if not ing.get("name"):
                errors.append("missing ingredient.name")

            if not ing.get("quantity"):
                errors.append("missing ingredient.quantity")

            if not ing.get("unit"):
                errors.append("missing ingredient.unit")

            if errors:
                invalid.append({"recipe_id": rid, "ingredient_id": ing.get("ingredient_id"), "errors": errors})
            else:
                valid.append(ing.get("ingredient_id"))

    return valid, invalid


def validate_steps(recipes):
    valid = []
    invalid = []

    for r in recipes:
        rid = r.get("recipe_id", "?")

        for st in r.get("steps", []):
            errors = []

            if not st.get("text"):
                errors.append("missing step.text")

            if st.get("step_no", 0) <= 0:
                errors.append("step_no must be positive")

            if errors:
                invalid.append({"recipe_id": rid, "step_no": st.get("step_no"), "errors": errors})
            else:
                valid.append(f"{rid}_step{st.get('step_no')}")

    return valid, invalid


def validate_interactions(interactions):
    valid = []
    invalid = []

    for it in interactions:
        errors = []

        rid = it.get("recipe_id", "?")

        # aggregated fields
        if it.get("views", -1) < 0:
            errors.append("views negative")

        if it.get("likes", -1) < 0:
            errors.append("likes negative")

        if it.get("cook_attempts", -1) < 0:
            errors.append("cook_attempts negative")

        if it.get("ratings_count", -1) < 0:
            errors.append("ratings_count negative")

        avg = it.get("avg_rating")
        if avg is not None and not (0 <= avg <= 5):
            errors.append("avg_rating must be 0–5")

        if errors:
            invalid.append({"recipe_id": rid, "errors": errors})
        else:
            valid.append(rid)

    return valid, invalid


# ----------------------------------------------------
# MAIN VALIDATOR
# ----------------------------------------------------
def main():
    recipes = load_json("recipes.json")
    interactions = load_json("interactions.json")

    report = {}

    # Validate recipes
    r_valid, r_invalid = validate_recipes(recipes)
    report["recipes_valid"] = len(r_valid)
    report["recipes_invalid"] = r_invalid

    # Validate ingredients
    i_valid, i_invalid = validate_ingredients(recipes)
    report["ingredients_valid"] = len(i_valid)
    report["ingredients_invalid"] = i_invalid

    # Validate steps
    s_valid, s_invalid = validate_steps(recipes)
    report["steps_valid"] = len(s_valid)
    report["steps_invalid"] = s_invalid

    # Validate aggregated interactions
    t_valid, t_invalid = validate_interactions(interactions)
    report["interactions_valid"] = len(t_valid)
    report["interactions_invalid"] = t_invalid

    # Write final validation report
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("📝 Validation Complete — See validator_report.json")


if __name__ == "__main__":
    main()
