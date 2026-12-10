import json
import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

CONNECTION_STRING = os.getenv("MONGO_CONNECTION_STRING")
if not CONNECTION_STRING:
    raise EnvironmentError("MONGO_CONNECTION_STRING not set in .env")

DATA_FILE = Path(__file__).parent / "mcu_universe.json"

with open(DATA_FILE) as f:
    data = json.load(f)

documents = data["mcu_content"]

client = MongoClient(CONNECTION_STRING)
collection = client["Marvel"]["mcu"]

collection.drop()
result = collection.insert_many(documents)

print(f"Inserted {len(result.inserted_ids)} documents into Marvel.mcu")
client.close()
