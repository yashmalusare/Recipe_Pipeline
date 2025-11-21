# beam_transform.py
import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions
import json
import uuid
import os

EXPORT_DIR = "export/"
OUT_DIR = "etl/"

os.makedirs(OUT_DIR, exist_ok=True)

def safe_csv(text):
    """Sanitize CSV fields."""
    if text is None:
        return ""
    return str(text).replace(",", ";").replace("\n"," ").replace("\r"," ")

class LoadJSON(beam.DoFn):
    def __init__(self, filename):
        self.filename = filename

    def process(self, element):
        filepath = EXPORT_DIR + self.filename
        if not os.path.exists(filepath):
            print(f"File NOT FOUND: {filepath}")
            return

        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        for d in data:
            yield d


# ---------------- Recipe CSV ----------------
class RecipeRow(beam.DoFn):
    def process(self, rec):
        row = [
            safe_csv(rec.get("recipe_id","")),
            safe_csv(rec.get("title","")),
            safe_csv(rec.get("description","")),
            safe_csv(rec.get("servings","")),
            safe_csv(rec.get("prep_time_min","")),
            safe_csv(rec.get("cook_time_min","")),
            safe_csv(rec.get("difficulty","")),
            safe_csv("|".join(rec.get("tags",[]))),
            safe_csv(rec.get("author_id","")),
            safe_csv(rec.get("created_at",""))
        ]
        yield ",".join(row)


# ---------------- Ingredients CSV ----------------
class IngredientRows(beam.DoFn):
    def process(self, rec):
        rid = rec.get("recipe_id","")
        for i in rec.get("ingredients", []):
            row = [
                safe_csv(i.get("ingredient_id") or str(uuid.uuid4())),
                safe_csv(rid),
                safe_csv(i.get("name","")),
                safe_csv(i.get("quantity","")),
                safe_csv(i.get("unit",""))
            ]
            yield ",".join(row)


# ---------------- Steps CSV ----------------
class StepRows(beam.DoFn):
    def process(self, rec):
        rid = rec.get("recipe_id","")
        for s in rec.get("steps", []):
            row = [
                safe_csv(str(uuid.uuid4())),     # step_id
                safe_csv(rid),
                safe_csv(s.get("step_no","")),
                safe_csv(s.get("text","")),
                safe_csv(s.get("estimated_min",""))
            ]
            yield ",".join(row)


# ---------------- Aggregated Interactions CSV ----------------
class InteractionRows(beam.DoFn):
    def process(self, it):
        row = [
            safe_csv(it.get("recipe_id","")),
            safe_csv(it.get("views","")),
            safe_csv(it.get("likes","")),
            safe_csv(it.get("cook_attempts","")),
            safe_csv(it.get("ratings_count","")),
            safe_csv(it.get("avg_rating",""))
        ]
        yield ",".join(row)



def run():
    options = PipelineOptions()
    p = beam.Pipeline(options=options)

    # ---- LOAD JSON ----
    recipes = (
        p
        | "StartRecipes" >> beam.Create([None])
        | "LoadRecipesJSON" >> beam.ParDo(LoadJSON("recipes.json"))
    )

    interactions = (
        p
        | "StartInteractions" >> beam.Create([None])
        | "LoadInteractionsJSON" >> beam.ParDo(LoadJSON("interactions.json"))
    )

    # ---------------- Write recipe.csv ----------------
    (recipes
     | "RecipeToRows" >> beam.ParDo(RecipeRow())
     | "WriteRecipeCSV" >> beam.io.WriteToText(
            OUT_DIR + "recipe",
            file_name_suffix=".csv",
            shard_name_template="",
            header="recipe_id,title,description,servings,prep_time_min,cook_time_min,difficulty,tags,author_id,created_at"
        ))

    # ---------------- Write ingredients.csv ----------------
    (recipes
     | "IngredientsToRows" >> beam.ParDo(IngredientRows())
     | "WriteIngredientsCSV" >> beam.io.WriteToText(
            OUT_DIR + "ingredients",
            file_name_suffix=".csv",
            shard_name_template="",
            header="ingredient_id,recipe_id,name,quantity,unit"
        ))

    # ---------------- Write steps.csv ----------------
    (recipes
     | "StepsToRows" >> beam.ParDo(StepRows())
     | "WriteStepsCSV" >> beam.io.WriteToText(
            OUT_DIR + "steps",
            file_name_suffix=".csv",
            shard_name_template="",
            header="step_id,recipe_id,step_no,text,estimated_min"
        ))

    # ---------------- Write interactions.csv ----------------
    (interactions
     | "InteractionsToRows" >> beam.ParDo(InteractionRows())
     | "WriteInteractionsCSV" >> beam.io.WriteToText(
            OUT_DIR + "interactions",
            file_name_suffix=".csv",
            shard_name_template="",
            header="recipe_id,views,likes,cook_attempts,ratings_count,avg_rating"
        ))

    p.run().wait_until_finish()
    print("Beam ETL completed! CSVs are ready in etl/ folder.")


if __name__ == "__main__":
    run()
