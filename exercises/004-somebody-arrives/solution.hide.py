from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Refugio Canela")

ANIMALS = [
    {"id": 1, "name": "Toby", "kind": "dog", "age": 7},
    {"id": 2, "name": "Luna", "kind": "cat", "age": 3},
    {"id": 4, "name": "Pipo", "kind": "rabbit", "age": 1},
]


class AnimalIn(BaseModel):
    name: str = Field(min_length=1)
    kind: Literal["dog", "cat", "rabbit"]
    age: int = Field(ge=0)


@app.get("/animals")
def list_animals():
    return ANIMALS


@app.post("/animals", status_code=201)
def create_animal(animal: AnimalIn):
    new_id = max((row["id"] for row in ANIMALS), default=0) + 1
    new_animal = {"id": new_id, **animal.model_dump()}
    ANIMALS.append(new_animal)
    return new_animal


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
