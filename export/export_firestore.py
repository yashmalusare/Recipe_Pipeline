# export_firestore.py
from firebase_admin import credentials, firestore, initialize_app
import json
import os

# Path to service account (modify if needed)
SERVICE_ACCOUNT = os.path.join(os.path.dirname(__file__), '..', 'firestore_setup', 'sva.json')

cred = credentials.Certificate(SERVICE_ACCOUNT)
initialize_app(cred)
db = firestore.client()

EXPORT_DIR = os.path.dirname(__file__)
os.makedirs(EXPORT_DIR, exist_ok=True)

collections = ["recipes", "users", "interactions"]

for coll in collections:
    print(f"Exporting collection: {coll}")
    docs = [doc.to_dict() for doc in db.collection(coll).stream()]
    out_path = os.path.join(EXPORT_DIR, f"{coll}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(docs, f, indent=2, ensure_ascii=False)
    print(f"Wrote {len(docs)} documents → {out_path}")
