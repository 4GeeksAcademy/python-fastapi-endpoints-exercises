from fastapi import FastAPI

app = FastAPI(title="Refugio Canela")

ANIMALS = [
    {"id": 1, "name": "Toby", "kind": "dog", "age": 7},
    {"id": 2, "name": "Luna", "kind": "cat", "age": 3},
    {"id": 4, "name": "Pipo", "kind": "rabbit", "age": 1},
    {"id": 5, "name": "Nala", "kind": "dog", "age": 2},
    {"id": 6, "name": "Rocky", "kind": "dog", "age": 10},
]


@app.get("/animals")
def list_animals():
    return ANIMALS


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
