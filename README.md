

<div align="center" style="margin-bottom:5px; margin-top:10px;">
  <img src="images/logo.png" width="150" style="border-radius:15px;" />
</div>



<div align="center" style="padding:10px 0;">
  
  <h1 style="font-size:48px; margin:0; font-weight:900; color:#222;">
    Recipe Analytics Pipeline
  </h1>

  <p style="font-size:18px; margin-top:8px; color:#666;">
    <b>Yash Sudam Malusare</b> • Data Engineer • <i>yash.s.malusare@gmail.com</i>
  </p>
</div>

<!-- Quick badges -->
<p align="center" style="margin-top:6px;">

  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python" style="margin-right:6px;" />
  <img src="https://img.shields.io/badge/Apache%20Beam-ETL-orange.svg" alt="Beam" style="margin-right:6px;" />
  <img src="https://img.shields.io/badge/Firebase-Firestore-yellow.svg" alt="Firestore" style="margin-right:6px;" />
  <img src="https://img.shields.io/badge/Pandas-Analytics-green.svg" alt="Pandas" />
</p>




<hr style="height:2px;background:#444;border:none;margin:18px 0;">




<h2 style="font-size:30px;">Overview</h2>
<p style="font-size:16px;line-height:1.6;">
This repository implements an end-to-end Data Engineering pipeline for recipe analytics. It demonstrates:
<ul style="font-size:16px;">
  <li>Firestore as source (real + synthetic recipes)</li>
  <li>Export to JSON</li>
  <li>Apache Beam ETL (Python SDK) to transform JSON → normalized CSV</li>
  <li>Data quality validation</li>
  <li>Analytics (Pandas) and visualizations (Matplotlib)</li>
  <li>Complete documentation: ERD, architecture, README and LaTeX</li>
</ul>
This README contains full instructions, code skeletons, and usage examples.
</p>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">Architecture Diagram</h2>

<!-- You can change this path to images/pipeline_architecture.png in your repo -->
<p><img alt="Pipeline Architecture" src="images/Project_Architecture.jpg" width="95%" /></p>




<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">🧬 Data Model (Detailed)</h2>

<p style="font-size:16px;">
The pipeline normalizes Firestore nested documents into relational CSV tables. The canonical tables are:
</p>

<table style="width:100%;font-size:15px;border-collapse:collapse;">
  <tr style="background:#f5f5f5"><th style="border:1px solid #ddd;padding:8px">Table</th><th style="border:1px solid #ddd;padding:8px">Key Columns (excerpt)</th><th style="border:1px solid #ddd;padding:8px">Notes</th></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">recipes</td><td style="border:1px solid #ddd;padding:8px">recipe_id (PK), title, description, servings, prep_time_min, cook_time_min, difficulty, tags, author_id (FK), created_at</td><td style="border:1px solid #ddd;padding:8px">One row per recipe — primary table.</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">ingredients</td><td style="border:1px solid #ddd;padding:8px">ingredient_id (PK), recipe_id (FK), name, quantity, unit</td><td style="border:1px solid #ddd;padding:8px">One row per ingredient per recipe.</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">steps</td><td style="border:1px solid #ddd;padding:8px">step_id (PK), recipe_id (FK), step_no, text, estimated_min</td><td style="border:1px solid #ddd;padding:8px">Ordered procedural steps.</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">users</td><td style="border:1px solid #ddd;padding:8px">user_id (PK), name, email, joined_at</td><td style="border:1px solid #ddd;padding:8px">Authors and users.</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">interactions</td><td style="border:1px solid #ddd;padding:8px">interaction_id (PK), recipe_id (FK), views, likes, cook_attempts, ratings_count, avg_rating</td><td style="border:1px solid #ddd;padding:8px">Aggregated engagement metrics per recipe.</td></tr>
</table>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">


<h2 style="font-size:28px;">Entity Relationhip Diagram</h2>

<p style="font-size:16px;">
This Entity Relationship Diagram (ERD) illustrates how nested Firestore recipe documents are
normalized into structured relational tables. It highlights key entities such as Recipes, Ingredients,
Steps, Users, and Ratings, along with the relationships between them. The ERD helps ensure a clean,
consistent relational model for downstream analytics and CSV generation.
</p>



<p><img alt="Pipeline Architecture" src="images/ERD.png" width="95%" /></p>
<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">📁 Project Structure</h2>
<pre style="background:#f8f8f8;padding:12px;border-radius:6px;font-size:14px;">
recipe-pipeline/
│   README.md
│   main.tex
│
├── firestore_setup/
│      insert_my_recipe.py
│      generate_synthetic_mixed.py
│      sample_my_recipe.json
│
├── export/
│      recipes.json
│      users.json
│      interactions.json
│
├── beam_pipeline/
│      beam_transform_aggregated.py
│
├── etl/
│      transform.py          # fallback / convenient Python transform
│      recipe.csv
│      ingredients.csv
│      steps.csv
│      interactions.csv
│
├── validation/
│      validator.py
│      validator_report.json
│
├── analytics/
│      insights.py
│      analytics_notebook.ipynb
│      insights.md
│      
│
└── images/
       logo.png
       erd.png
       pipeline_architecture.png
       other plots

</pre>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">⚙️ Setup & Dependencies</h2>

<p style="font-size:15px;">Install Python packages used in the project:</p>

<pre style="background:#efefef;padding:10px;border-radius:6px;">
pip install firebase-admin apache-beam pandas matplotlib python-dateutil
</pre>

> If you are on Windows and get issues with Apache Beam, install via:
<pre style="background:#efefef;padding:10px;border-radius:6px;">
pip install apache-beam[gcp]   # optional extras if deploying to GCP later
</pre>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">🔁 Full Execution Workflow (Step-by-step)</h2>

<ol style="font-size:15px;line-height:1.6">
  <li><strong>Insert your recipe (Ukadiche Modak)</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python firestore_setup/insert_my_recipe.py</pre>
  </li>

  <li><strong>Generate synthetic recipes + users + interactions</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python firestore_setup/generate_synthetic_mixed.py</pre>
  </li>

  <li><strong>Export Firestore collections to JSON</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python export/export_firestore.py</pre>
    (Creates <code>export/recipes.json</code>, <code>export/users.json</code>, <code>export/interactions.json</code>.)
  </li>

  <li><strong>Run Apache Beam ETL</strong> (preferred):
    <pre style="background:#f4f4f4;padding:8px;">python beam_pipeline/beam_transform_aggregated.py</pre>
  </li>

  <li><strong>Fallback ETL (pure Python)</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python etl/transform.py</pre>
  </li>

  <li><strong>Validate CSVs</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python validation/validator.py</pre>
  </li>

  <li><strong>Compute analytics</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python analytics/insights.py</pre>
  </li>

  <li><strong>Generate visualizations</strong>:
    <pre style="background:#f4f4f4;padding:8px;">python analytics/visualize.py</pre>
  </li>
</ol>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">ETL / ELT Process Overview (Detailed)</h2>

<p style="font-size:15px;line-height:1.6;">
<strong>Goal:</strong> Convert nested JSON exports from Firestore into normalized CSV tables suitable for SQL-style analytics.

<strong>Key steps:</strong>
<ul style="font-size:15px;">
  <li><strong>Load JSON</strong> — parse <code>recipes.json</code> and <code>interactions.json</code>.</li>
  <li><strong>Normalize</strong> — flatten nested arrays into separate tables (ingredients, steps).</li>
  <li><strong>Sanitize</strong> — remove / escape newlines & commas from text to keep CSV clean.</li>
  <li><strong>UUIDs & Keys</strong> — ensure every ingredient & step has a stable id (generate if missing).</li>
  <li><strong>Write CSV</strong> — write header + rows; Beam uses <code>WriteToText</code> with no sharding to produce single files.</li>
</ul>
</p>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">Data Quality Validation</h2>

<p style="font-size:15px;">Validation checks implemented in <code>validation/validator.py</code>:</p>

<table style="width:100%;font-size:15px;border-collapse:collapse;">
  <tr style="background:#f5f5f5"><th style="border:1px solid #ddd;padding:8px">Rule</th><th style="border:1px solid #ddd;padding:8px">Description</th><th style="border:1px solid #ddd;padding:8px">Failure Action</th></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">Required fields</td><td style="border:1px solid #ddd;padding:8px">Check presence of recipe_id, title, ingredients, steps</td><td style="border:1px solid #ddd;padding:8px">Mark invalid; include error reason in report</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">Numeric positivity</td><td style="border:1px solid #ddd;padding:8px">prep_time_min, cook_time_min, views, likes >= 0</td><td style="border:1px solid #ddd;padding:8px">Flag negative values</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">Difficulty enum</td><td style="border:1px solid #ddd;padding:8px">Allowed values: Easy, Medium, Hard</td><td style="border:1px solid #ddd;padding:8px">Normalize or flag</td></tr>
  <tr><td style="border:1px solid #ddd;padding:8px">Non-empty arrays</td><td style="border:1px solid #ddd;padding:8px">ingredients and steps must have ≥1 element</td><td style="border:1px solid #ddd;padding:8px">Flag records</td></tr>
</table>

<p style="font-size:15px;">The validator writes a file: <code>validation/validator_report.json</code> with lists of valid & invalid records and error details.</p>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">Analytics & Insights (What & How)</h2>

<h1>Recipe Analytics & NLP</h1>

<p>
This project analyzes recipe data using <b>NLP, machine learning, and statistical analysis</b>.
It also includes data cleaning, visualization, and clustering techniques to build deep insights into the recipe dataset.
</p>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2>Key Analysis</h2>


  <li><b>Ingredient Frequency Analysis</b> – Identifies the most common ingredients across all recipes.</li>


```bash
# Ingredient Frequency Analysis
recipes_df["ingredient_names"] = recipes_df["ingredients"].apply(lambda lst: [i["name"].lower() for i in lst])
all_ings = [i for sub in recipes_df["ingredient_names"] for i in sub]
ingredient_counts = Counter(all_ings)
ingredient_counts.most_common(20)
```
Output:
```bash
[('coconut milk', 7),
 ('eggs', 7),
 ('chili powder', 6),
 ('jaggery', 5),
 ('ginger', 5),
 ('coconut', 5),
 ('garlic', 5),
 ('cardamom', 5),
 ('rice flour', 4),
 ('ghee', 4),
 ('bell pepper', 4),
 ('chicken', 4),
 ('turmeric', 4),
 ('all-purpose flour', 4),
 ('wheat flour', 4),
 ('cream', 4),
 ('beef', 4),
 ('tomato', 4),
 ('vinegar', 4),
 ('coriander', 4)]
```


  <li><b>Ingredient Co-Occurrence Network</b> – Builds relationships between ingredients used together.</li>



```bash
pairs = Counter()
for lst in recipes_df["ingredient_names"]:
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            pairs[(lst[i], lst[j])] += 1

pairs.most_common(30)
```

Output:

```bash
[(('bell pepper', 'pork'), 2),
 (('turmeric', 'ginger'), 2),
 (('onion', 'wheat flour'), 2),
 (('wheat flour', 'pasta'), 2),
 (('coconut milk', 'cream'), 2),
 (('beef', 'wheat flour'), 2),
 (('beef', 'coconut'), 2),
 (('wheat flour', 'jaggery'), 2),
 (('coconut', 'jaggery'), 2),
 (('coconut', 'garlic'), 2),
 (('jaggery', 'garlic'), 2),
 (('rice', 'rice flour'), 2),
 (('bell pepper', 'tomato'), 2),
 (('coconut milk', 'bell pepper'), 2),
 (('coconut milk', 'coconut'), 2),
 (('coconut milk', 'pork'), 2),
 (('milk', 'garlic'), 2),
 (('jaggery', 'beef'), 2),
 (('jaggery', 'vinegar'), 2),
 (('beef', 'vinegar'), 2),
 (('coconut', 'vinegar'), 2),
 (('garlic', 'vinegar'), 2),
 (('eggs', 'vinegar'), 2),
 (('chili powder', 'coriander'), 2),
 (('cumin', 'lemon'), 2),
 (('cumin', 'cream'), 2),
 (('cumin', 'coconut milk'), 2),
 (('lemon', 'cream'), 2),
 (('coconut milk', 'cardamom'), 2),
 (('eggs', 'fish sauce'), 2)]

```
  <li><b>Recipe Complexity Scoring</b> – Measures complexity using steps, ingredients, and text length.</li>

```bash 
recipes_df["num_steps"] = recipes_df["steps"].str.len()
recipes_df["num_ingredients"] = recipes_df["ingredient_names"].str.len()
recipes_df["complexity"] = recipes_df["num_steps"]*0.6 + recipes_df["num_ingredients"]*0.4
recipes_df[["title","complexity"]]
```
```bash 
	title	complexity
0	Ukadiche Modak	5.2
1	Classic Margherita Pizza	6.6
2	Spanish Tortilla	6.0
3	Pancakes with Maple Syrup	7.4
4	French Omelette	6.2
5	Chicken Biryani	5.2
6	Veggie Burrito	8.0
7	Sushi Rolls	7.4
8	Chocolate Brownies	8.4
9	Lemon Drizzle Cake	6.4
10	Masala Dosa	6.8
11	Tomato Basil Soup	6.8
12	Chicken Alfredo Pasta	6.8
13	Cajun Jambalaya	8.6
14	Vegetable Stir-Fry Noodles	6.6
15	Beef Tacos	8.4
16	Shakshuka	5.2
17	Pad Thai	7.2
18	Miso Ramen	7.8
19	Greek Salad	8.6
20	Falafel Wrap	8.0
```




  
  <li><b>NLP Readability Analysis</b> – Calculates Flesch score, tokens per step, sentence complexity.</li>

```bash 
recipes_df["readability"] = recipes_df["steps_joined"].apply(textstat.flesch_reading_ease)
recipes_df[["title","readability"]]
```
```bash 
	title	readability
0	Ukadiche Modak	84.375884
1	Classic Margherita Pizza	68.109470
2	Spanish Tortilla	64.115472
3	Pancakes with Maple Syrup	65.536179
4	French Omelette	66.780434
5	Chicken Biryani	67.263034
6	Veggie Burrito	65.640303
7	Sushi Rolls	68.077767
8	Chocolate Brownies	63.188484
9	Lemon Drizzle Cake	66.222426
10	Masala Dosa	64.185862
11	Tomato Basil Soup	64.001923
12	Chicken Alfredo Pasta	66.958597
13	Cajun Jambalaya	65.276856
14	Vegetable Stir-Fry Noodles	64.697437
15	Beef Tacos	65.067622
16	Shakshuka	67.674106
17	Pad Thai	65.817645
18	Miso Ramen	66.792576
19	Greek Salad	66.720603
20	Falafel Wrap	65.124937

```
  <li><b>TF-IDF Keyword Extraction</b> – Extracts the most important words per recipe.</li>

```bash 
tfidf = TfidfVectorizer(stop_words="english")
X = tfidf.fit_transform(recipes_df["full_text"])

def keywords(idx, n=10):
    row = X[idx].toarray().ravel()
    top = row.argsort()[-n:][::-1]
    return list(tfidf.get_feature_names_out()[top])

recipes_df["keywords"] = recipes_df.index.map(lambda i: keywords(i))
recipes_df[["title","keywords"]]

```
```bash 
	title	keywords
0	Ukadiche Modak	[dough, tsp, jaggery, ghee, modaks, coconut, f...
1	Classic Margherita Pizza	[check, seconds, stir, flame, add, micro, usin...
2	Spanish Tortilla	[check, seconds, flame, stir, wooden, spatula,...
3	Pancakes with Maple Syrup	[check, seconds, stir, micro, flame, using, 30...
4	French Omelette	[check, seconds, stir, micro, flame, using, 30...
5	Chicken Biryani	[check, seconds, flame, stir, add, biryani, mi...
6	Veggie Burrito	[check, seconds, stir, flame, add, micro, usin...
7	Sushi Rolls	[check, seconds, stir, micro, flame, using, 30...
8	Chocolate Brownies	[check, seconds, stir, wooden, spatula, micro,...
9	Lemon Drizzle Cake	[check, seconds, stir, flame, micro, using, ad...
10	Masala Dosa	[check, seconds, stir, flame, spatula, add, mi...
11	Tomato Basil Soup	[check, seconds, stir, flame, tomato, soup, ba...
12	Chicken Alfredo Pasta	[check, seconds, stir, flame, add, micro, usin...
13	Cajun Jambalaya	[check, seconds, stir, spatula, micro, flame, ...
14	Vegetable Stir-Fry Noodles	[check, seconds, stir, flame, add, micro, sili...
15	Beef Tacos	[check, seconds, stir, flame, add, spatula, mi...
16	Shakshuka	[check, seconds, stir, flame, shakshuka, micro...
17	Pad Thai	[check, seconds, stir, flame, spatula, micro, ...
18	Miso Ramen	[check, seconds, stir, flame, micro, using, ad...
19	Greek Salad	[check, seconds, stir, flame, add, micro, usin...

```
  <li><b>Topic Modeling (LDA)</b> – Groups recipes into semantic topics.</li>

```bash 
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

# Convert text into count vectors
count_vec = CountVectorizer(stop_words="english", max_features=5000)
Xc = count_vec.fit_transform(recipes_df["full_text"])

# Train LDA model
lda = LatentDirichletAllocation(n_components=5, random_state=42)
topics = lda.fit_transform(Xc)

# Display top words per topic
def display_topic_words(model, feature_names, n_top=10):
    topic_terms = []
    for idx, topic in enumerate(model.components_):
        terms = [feature_names[i] for i in topic.argsort()[-n_top:][::-1]]
        topic_terms.append((idx, terms))
    return topic_terms

topic_words = display_topic_words(lda, count_vec.get_feature_names_out())
topic_words
```
```bash 
[(0,
  ['24',
   'shakshuka',
   'soup',
   'tomato',
   'basil',
   'spanish',
   'tortilla',
   'biryani',
   'rolls',
   'sushi']),
 (1,
  ['seconds',
   'check',
   'stir',
   'flame',
   'add',
   'micro',
   '30',
   'using',
   'spatula',
   'ingredients']),
 (2,
  ['turn',
   'gas',
...
   'spanish',
   'tortilla',
   'biryani',
   'rolls',
   'sushi'])]
```
  <li><b>Recipe Similarity (Cosine Similarity)</b> – Finds similar recipes using text embeddings.</li>

```bash 
sim_mat = cosine_similarity(X)

def recommend(idx, n=5):
    sims = sim_mat[idx]
    top = sims.argsort()[::-1][1:n+1]
    return recipes_df.iloc[top][["title","description"]]

recommend(0)
```
```bash 
	title	description
16	Shakshuka	Shakshuka â€” auto-generated detailed recipe f...
5	Chicken Biryani	Chicken Biryani â€” auto-generated detailed re...
14	Vegetable Stir-Fry Noodles	Vegetable Stir-Fry Noodles â€” auto-generated ...
2	Spanish Tortilla	Spanish Tortilla â€” auto-generated detailed r...
6	Veggie Burrito	Veggie Burrito â€” auto-generated detailed rec...

```
  <li><b>KMeans Clustering</b> – Assigns recipes to clusters based on embeddings.</li>

```bash 
km = KMeans(n_clusters=6, random_state=42)
recipes_df["cluster"] = km.fit_predict(X)
recipes_df[["title","cluster"]]
```
```bash 
	title	cluster
0	Ukadiche Modak	2
1	Classic Margherita Pizza	4
2	Spanish Tortilla	4
3	Pancakes with Maple Syrup	5
4	French Omelette	0
5	Chicken Biryani	1
6	Veggie Burrito	1
7	Sushi Rolls	0
8	Chocolate Brownies	1
9	Lemon Drizzle Cake	1
10	Masala Dosa	4
11	Tomato Basil Soup	3
12	Chicken Alfredo Pasta	1
13	Cajun Jambalaya	1
14	Vegetable Stir-Fry Noodles	1
15	Beef Tacos	4
16	Shakshuka	4
17	Pad Thai	1
18	Miso Ramen	1
19	Greek Salad	1
20	Falafel Wrap	4
```
  <li><b>Rating Prediction (Random Forest)</b> – Predicts recipe quality based on metadata.</li>

```bash 
recipes_df = recipes_df.merge(inter_df, on="recipe_id", how="left")

recipes_df.fillna(0, inplace=True)

X_train = recipes_df[["num_steps","num_ingredients","views","likes"]]
y_train = recipes_df["avg_rating"].astype(float)

reg = RandomForestRegressor()
reg.fit(X_train, y_train)
reg.feature_importances_
```
```bash 
array([0.12846362, 0.14470211, 0.44815327, 0.278681  ])
```

  <li><b>User Cohort Analysis</b> – Tracks monthly growth of users.</li>

```bash 
users_df["joined_at"] = pd.to_datetime(users_df["joined_at"])
users_df["cohort_month"] = users_df["joined_at"].dt.to_period("M")
users_df["cohort_month"].value_counts().sort_index()
```
```bash 
cohort_month
2024-12    7
2025-01    4
2025-02    1
2025-03    3
2025-04    5
2025-05    6
2025-06    5
2025-07    5
2025-08    4
2025-09    2
2025-10    5
2025-11    3
Freq: M, Name: count, dtype: int64
```
  <li><b>User Engagement Analysis</b> – Analyzes views, likes, ratings, and cook attempts.</li>

```bash 
inter_df[["views","likes","ratings_count"]].describe()
```
```bash 
	views	likes	ratings_count
count	21.000000	21.000000	21.000000
mean	219.476190	14.238095	3.571429
std	136.833702	12.505618	6.169047
min	22.000000	0.000000	0.000000
25%	122.000000	5.000000	1.000000
50%	185.000000	12.000000	2.000000
75%	335.000000	21.000000	3.000000
max	467.000000	42.000000	24.000000

```
</ol>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2>Visualizations</h2>

<ol>
  <li><b>Ingredient Frequency Bar Chart</b></li>
  <img src="images/Ingredient_Freq.png" width="600">

  <li><b>Steps vs Ingredients Scatter Plot</b></li>
  <img src="images/steps_vs_Ingredients.png" width="600">

  <li><b>User Growth Over Time (Line Chart)</b></li>
  <img src="images/user_growth.png" width="600">

  <li><b>Recipe Rating Distribution</b></li>
  <img src="images/recipe_rating_dist.png" width="600">

  
</ol>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">




<h2>⚙️ Technologies Used</h2>
<ul>
  <li>Python</li>
  <li>Pandas, NumPy</li>
  <li>Scikit-Learn</li>
  <li>Matplotlib</li>
  <li>NLP (TF-IDF, LDA, Cosine Similarity)</li>
</ul>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">🧾 Code: Main Python Files (skeletons)</h2>

<p style="font-size:15px;">Below are ready-to-use code skeletons for each file. Paste them into the corresponding files in your repo and adjust paths/credentials as needed.</p>

<h3 style="font-size:20px;">1) <code>firestore_setup/insert_my_recipe.py</code></h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid #4CAF50;">
# insert_my_recipe.py
from firebase_admin import credentials, firestore, initialize_app
import json, os

KEY_PATH = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS', 'sva.json')

cred = credentials.Certificate(KEY_PATH)
initialize_app(cred)
db = firestore.client()

with open('firestore_setup/sample_my_recipe.json', 'r', encoding='utf-8') as f:
    recipe = json.load(f)

db.collection('recipes').document(recipe['recipe_id']).set(recipe)
print('Inserted recipe:', recipe['recipe_id'])
</pre>

<h3 style="font-size:20px;">2) <code>firestore_setup/generate_synthetic_mixed.py</code></h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid #4CAF50;">
# generate_synthetic_mixed.py
# Generates synthetic recipes, users and aggregated interactions.
import json, random, uuid, os
from datetime import datetime, timedelta

OUT = 'export'
os.makedirs(OUT, exist_ok=True)

# shortened example - expand to 20 recipes & 50 users
def gen_user(i):
    return {"user_id": f"user_{i}", "name": f"User {i}", "email": f"user{i}@example.com",
            "joined_at": (datetime.utcnow()-timedelta(days=random.randint(0,365))).isoformat()+'Z'}

def gen_recipe(i, author_id):
    rid = f"syn_rec_{i}"
    return {
        "recipe_id": rid,
        "title": f"Sample Dish {i}",
        "description": "Auto-generated",
        "servings": random.randint(1,6),
        "prep_time_min": random.randint(5,60),
        "cook_time_min": random.randint(5,90),
        "difficulty": random.choice(['Easy','Medium','Hard']),
        "ingredients":[{"ingredient_id":str(uuid.uuid4()), "name":"Salt", "quantity":"1","unit":"tsp"}],
        "steps":[{"step_no":1,"text":"Do something","estimated_min":5}],
        "tags":["test"],
        "created_at":datetime.utcnow().isoformat()+'Z',
        "author_id": author_id
    }

users = [gen_user(i) for i in range(1,51)]
recipes = [gen_recipe(i, random.choice(users)['user_id']) for i in range(1,21)]
interactions = []
for r in recipes:
    interactions.append({
        "interaction_id": f"int_{r['recipe_id']}",
        "recipe_id": r['recipe_id'],
        "views": random.randint(10,500),
        "likes": random.randint(0,100),
        "cook_attempts": random.randint(0,50),
        "ratings_count": random.randint(0,50),
        "avg_rating": round(random.uniform(3.0,5.0),2)
    })

with open(os.path.join(OUT,'recipes.json'),'w',encoding='utf-8') as f:
    json.dump(recipes,f,indent=2)
with open(os.path.join(OUT,'users.json'),'w',encoding='utf-8') as f:
    json.dump(users,f,indent=2)
with open(os.path.join(OUT,'interactions.json'),'w',encoding='utf-8') as f:
    json.dump(interactions,f,indent=2)

print('Wrote synthetic exports to', OUT)
</pre>

<h3 style="font-size:20px;">3) <code>beam_pipeline/beam_transform_aggregated.py</code> (Apache Beam)</h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid #2196F3;">
# beam_transform_aggregated.py
import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions
import json, uuid, os

EXPORT_DIR = 'export'
OUT_DIR = 'etl'
os.makedirs(OUT_DIR, exist_ok=True)

class LoadJSON(beam.DoFn):
    def __init__(self, filename): self.filename = filename
    def process(self, element):
        with open(os.path.join(EXPORT_DIR,self.filename),'r',encoding='utf-8') as f:
            data = json.load(f)
        for d in data: yield d

class RecipeRow(beam.DoFn):
    def process(self, rec):
        yield ','.join([
            str(rec.get('recipe_id','')),
            '"' + str(rec.get('title','')).replace('"','""') + '"',
            str(rec.get('servings','')),
            str(rec.get('prep_time_min','')),
            str(rec.get('cook_time_min','')),
            rec.get('difficulty',''),
            '"' + '|'.join(rec.get('tags',[])) + '"',
            rec.get('author_id',''),
            rec.get('created_at','')
        ])

class IngredientRows(beam.DoFn):
    def process(self, rec):
        rid = rec.get('recipe_id')
        for i in rec.get('ingredients',[]):
            yield ','.join([i.get('ingredient_id') or str(uuid.uuid4()), rid, i.get('name',''), i.get('quantity',''), i.get('unit','')])

class StepRows(beam.DoFn):
    def process(self, rec):
        rid = rec.get('recipe_id')
        for s in rec.get('steps',[]):
            yield ','.join([str(uuid.uuid4()), rid, str(s.get('step_no','')), '"' + s.get('text','').replace('"','""') + '"', str(s.get('estimated_min',''))])

class InteractionRows(beam.DoFn):
    def process(self, it):
        yield ','.join([it.get('interaction_id') or str(uuid.uuid4()), it.get('recipe_id',''), str(it.get('views','')), str(it.get('likes','')), str(it.get('cook_attempts','')), str(it.get('ratings_count','')), str(it.get('avg_rating',''))])

def run():
    p = beam.Pipeline(options=PipelineOptions())
    recipes = p | 'LoadRecipes' >> beam.Create([None]) | beam.ParDo(LoadJSON('recipes.json'))
    interactions = p | 'LoadInteractions' >> beam.Create([None]) | beam.ParDo(LoadJSON('interactions.json'))

    (recipes | 'RecipeRows' >> beam.ParDo(RecipeRow()) | 'WriteRecipes' >> beam.io.WriteToText(os.path.join(OUT_DIR,'recipe'), file_name_suffix='.csv', shard_name_template=''))
    (recipes | 'IngredientRows' >> beam.ParDo(IngredientRows()) | 'WriteIngredients' >> beam.io.WriteToText(os.path.join(OUT_DIR,'ingredients'), file_name_suffix='.csv', shard_name_template=''))
    (recipes | 'StepRows' >> beam.ParDo(StepRows()) | 'WriteSteps' >> beam.io.WriteToText(os.path.join(OUT_DIR,'steps'), file_name_suffix='.csv', shard_name_template=''))
    (interactions | 'InteractionRows' >> beam.ParDo(InteractionRows()) | 'WriteInteractions' >> beam.io.WriteToText(os.path.join(OUT_DIR,'interactions'), file_name_suffix='.csv', shard_name_template=''))

    p.run().wait_until_finish()

if __name__ == '__main__':
    run()
</pre>

<h3 style="font-size:20px;">4) <code>etl/transform.py</code> (fallback Python transform)</h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid:#FF9800;">
# transform.py
import os, json, csv, uuid
EXPORT_DIR = 'export'
OUT_DIR = 'etl'
os.makedirs(OUT_DIR, exist_ok=True)

def load_json(fname): 
    p = os.path.join(EXPORT_DIR,fname)
    return json.load(open(p,'r',encoding='utf-8')) if os.path.exists(p) else []

recipes = load_json('recipes.json')
interactions = load_json('interactions.json')

with open(os.path.join(OUT_DIR,'recipe.csv'),'w',newline='',encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['recipe_id','title','description','servings','prep_time_min','cook_time_min','difficulty','tags','author_id','created_at'])
    w.writeheader()
    for r in recipes:
        w.writerow({
            'recipe_id': r.get('recipe_id',''),
            'title': r.get('title',''),
            'description': r.get('description',''),
            'servings': r.get('servings',''),
            'prep_time_min': r.get('prep_time_min',''),
            'cook_time_min': r.get('cook_time_min',''),
            'difficulty': r.get('difficulty',''),
            'tags': '|'.join(r.get('tags',[])),
            'author_id': r.get('author_id',''),
            'created_at': r.get('created_at','')
        })
# ingredients & steps similar...
print('ETL (fallback) finished.')
</pre>

<h3 style="font-size:20px;">5) <code>validation/validator.py</code></h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid:#4CAF50;">
# validator.py
import json, os
EXPORT = 'export'
REPORT = 'validation/validator_report.json'
os.makedirs('validation',exist_ok=True)

def validate_recipe(r):
    errs = []
    if not r.get('recipe_id'): errs.append('missing recipe_id')
    if not r.get('title'): errs.append('missing title')
    if 'prep_time_min' in r and r.get('prep_time_min',0) < 0: errs.append('prep_time_min negative')
    if 'cook_time_min' in r and r.get('cook_time_min',0) < 0: errs.append('cook_time_min negative')
    if r.get('difficulty') not in {'Easy','Medium','Hard'}: errs.append('invalid difficulty')
    if not r.get('ingredients'): errs.append('no ingredients')
    if not r.get('steps'): errs.append('no steps')
    return errs

recipes = json.load(open(os.path.join(EXPORT,'recipes.json'),'r',encoding='utf-8'))
valid, invalid = [], []
for r in recipes:
    e = validate_recipe(r)
    if e: invalid.append({'recipe_id': r.get('recipe_id','?'), 'errors': e})
    else: valid.append(r.get('recipe_id'))
report = {'valid_recipes': len(valid),'invalid_recipes': invalid}
with open(REPORT,'w',encoding='utf-8') as f: json.dump(report,f,indent=2)
print('Validation finished. Report at', REPORT)
</pre>

<h3 style="font-size:20px;">6) <code>analytics/insights.py</code></h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid:#9C27B0;">
# insights.py
import pandas as pd
import os
os.makedirs('analytics/plots',exist_ok=True)
recipes = pd.read_csv('etl/recipe.csv')
ings = pd.read_csv('etl/ingredients.csv')
ints = pd.read_csv('etl/interactions.csv')

def top_ingredients():
    return ings.groupby('name')['recipe_id'].nunique().sort_values(ascending=False).head(20)

def avg_prep_time():
    return recipes['prep_time_min'].dropna().astype(float).mean()

insights = {
    'top_ingredients': top_ingredients().to_dict(),
    'avg_prep_time': avg_prep_time(),
    'difficulty_dist': recipes['difficulty'].value_counts().to_dict()
}

with open('analytics/insights.md','w',encoding='utf-8') as f:
    f.write('# Insights\\n\\n')
    for k,v in insights.items():
        f.write('## '+k+'\\n')
        f.write(str(v)+'\\n\\n')
print('Insights written to analytics/insights.md')
</pre>

<h3 style="font-size:20px;">7) <code>analytics/visualize.py</code></h3>

<pre style="background:#fafafa;padding:10px;border-left:4px solid:#2196F3;">
# visualize.py
import pandas as pd
import matplotlib.pyplot as plt, os
os.makedirs('analytics/plots',exist_ok=True)
recipes = pd.read_csv('etl/recipe.csv')
ings = pd.read_csv('etl/ingredients.csv')
ints = pd.read_csv('etl/interactions.csv')

# Example: Top ingredients bar
top = ings.groupby('name')['recipe_id'].nunique().sort_values(ascending=False).head(15)
plt.figure(figsize=(10,6))
top.plot(kind='bar')
plt.title('Top Ingredients')
plt.tight_layout()
plt.savefig('analytics/plots/top_ingredients.png',dpi=150)
plt.close()

# Difficulty distribution
plt.figure(figsize=(6,4))
recipes['difficulty'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Difficulty Distribution')
plt.savefig('analytics/plots/difficulty_dist.png',dpi=150)
plt.close()

print('Saved plots to analytics/plots')
</pre>

<hr>

<h2 style="font-size:26px;">✅ Example Outputs & Expected Files</h2>
<ul style="font-size:15px;">
  <li><code>etl/recipe.csv</code> — one row per recipe</li>
  <li><code>etl/ingredients.csv</code> — each ingredient row</li>
  <li><code>etl/steps.csv</code> — each step row</li>
  <li><code>etl/interactions.csv</code> — aggregated metrics</li>
  <li><code>validation/validator_report.json</code> — data quality report</li>
  <li><code>analytics/insights.md</code> — insights summary</li>
  <li><code>analytics/plots/*.png</code> — all charts</li>
</ul>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">🔧 Improvements & Roadmap</h2>

<p style="font-size:15px;"><strong>Short-term (1–2 days)</strong>:</p>
<ul style="font-size:15px;">
  <li>Refine synthetic generator to include cuisine, exact quantities and units</li>
  <li>Improve validator to attempt auto-corrections (e.g., normalize difficulty strings)</li>
  <li>Add small test suite (pytest) for ETL transforms</li>
</ul>

<p style="font-size:15px;"><strong>Medium-term (1–2 weeks)</strong>:</p>
<ul style="font-size:15px;">
  <li>Deploy Beam pipeline to Google Dataflow for scale</li>
  <li>Push cleaned CSVs to BigQuery and build dashboard (Looker Studio)</li>
  <li>Replace aggregated interactions with event logs and store in partitioned tables</li>
</ul>

<p style="font-size:15px;"><strong>Long-term / Research</strong>:</p>
<ul style="font-size:15px;">
  <li>Implement near-real-time ingestion using Cloud Functions + Pub/Sub</li>
  <li>Use ML to predict recipe popularity or suggest ingredient substitutions</li>
</ul>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">⚠️ Known Constraints</h2>
<ul style="font-size:15px;">
  <li>Local Beam → DirectRunner only; production needs Dataflow or Flink runner</li>
  <li>Firestore export requires service account setup</li>
  <li>Synthetic data may not reflect real user behavior</li>
  <li>Aggregated interactions lose per-user granular insights</li>
</ul>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">

<h2 style="font-size:28px;">📚 References & Helpful Links</h2>
<ul style="font-size:15px;">
  <li><a href="https://firebase.google.com/docs/firestore">Firestore docs</a></li>
  <li><a href="https://beam.apache.org/documentation/">Apache Beam docs</a></li>
  <li><a href="https://pandas.pydata.org/docs/">Pandas docs</a></li>
  <li><a href="https://matplotlib.org/stable/contents.html">Matplotlib docs</a></li>
</ul>




</ul>
</p>

<hr style="height:2px;background:#444;border:none;margin:18px 0;">
<p style="font-size:13px;color:#444;">MIT License © 2025 — Yash Sudam Malusare</p>

<!-- end README.md -->
