from fastapi import FastAPI, HTTPException

app = FastAPI(title="Refugio Canela")

ANIMALS = [
    {"id": 1, "name": "Toby", "kind": "dog", "age": 7},
    {"id": 2, "name": "Luna", "kind": "cat", "age": 3},
    {"id": 4, "name": "Pipo", "kind": "rabbit", "age": 1},
]


@app.get("/animals")
def list_animals():
    return ANIMALS


# Write GET /animals/{animal_id} here


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
