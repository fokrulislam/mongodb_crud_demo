# MCU Universe Dataset

A JSON dataset of Marvel Cinematic Universe content — movies, Disney+ series, network series, Netflix series, specials, and One-Shot short films — with a Python seed script and Jupyter notebook for MongoDB CRUD demonstrations.

![image](/images/mcu.png)

---

## Project Structure

```
mongodb_crud_demo/
├── mcu_universe.json       # MCU dataset (75 entries)
├── upload_to_mongodb.py    # Seed script — loads data into marvel.mcu
├── mcu_crud.ipynb          # Jupyter CRUD notebook
├── requirements.txt        # Python dependencies
├── .env.example            # Connection string template
├── .env                    # Your credentials (not committed)
└── images/                 # Diagrams used in the notebook
    ├── mongodb.png
    ├── mcu.png
    ├── insert_one.png
    ├── insert_many.png
    ├── find_one.png
    ├── find.png
    ├── aggregate.png
    ├── update_one.png
    ├── update_many.png
    ├── delete_one.png
    └── delete_many.png
```

---

## Prerequisites

- Python 3.8+
- A [MongoDB Atlas](https://www.mongodb.com/atlas) account with a cluster
- VS Code with the [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter) (if using the notebook in VS Code)

---

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 2. Configure your connection string

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```
MONGO_CONNECTION_STRING=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/
```

---

## 3. Seed the database

Run the seed script to load all 75 MCU documents into the **marvel.mcu** collection:

```bash
python upload_to_mongodb.py
```

Expected output:

```
Inserted 75 documents into marvel.mcu
```

> **Note:** The script drops the collection before inserting, so it is safe to re-run if you want to reset the data to its original state.

---

## 4. Run the CRUD notebook

### In VS Code

1. Open `mcu_crud.ipynb` in VS Code
2. Select a Python interpreter when prompted (top-right of the notebook)
3. Run cells individually with the **▶** button, or run all with **Run All**

### In Jupyter

```bash
jupyter notebook mcu_crud.ipynb
```

Then open the URL shown in the terminal (e.g. `http://localhost:8888`) and run cells from the **Cell → Run All** menu.

---

### What the notebook covers

| Section | Operations |
|---|---|
| **Create** | Insert a new placeholder document |
| **Read** | Lookup by title, filter by director/actor/genre, top 5 longest films, multi-season series, aggregations by type and decade |
| **Update** | Add a computed field to multiple documents; correct a single field |
| **Delete** | Remove the placeholder document; clean up added fields |

The notebook leaves the collection in its original state after all cells have run.
