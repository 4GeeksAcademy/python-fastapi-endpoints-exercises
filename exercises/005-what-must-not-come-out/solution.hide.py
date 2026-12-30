from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Refugio Canela")

ANIMALS = [
    {"id": 1, "name": "Toby", "kind": "dog", "age": 7, "given_by_phone": "555 0101"},
    {"id": 2, "name": "Luna", "kind": "cat", "age": 3, "given_by_phone": "555 0102"},
]


class AnimalIn(BaseModel):
    name: str = Field(min_length=1)
    kind: Literal["dog", "cat", "rabbit"]
    age: int = Field(ge=0)
    given_by_phone: str


class AnimalOut(BaseModel):
    id: int
    name: str
    kind: str
    age: int


@app.get("/animals", response_model=list[AnimalOut])
def list_animals():
    return ANIMALS


@app.get("/animals/{animal_id}", response_model=AnimalOut)
def get_animal(animal_id: int):
    for animal in ANIMALS:
        if animal["id"] == animal_id:
            return animal
    raise HTTPException(status_code=404, detail="Animal not found")


@app.post("/animals", status_code=201, response_model=AnimalOut)
def create_animal(animal: AnimalIn):
    new_id = max((row["id"] for row in ANIMALS), default=0) + 1
    new_animal = {"id": new_id, **animal.model_dump()}
    ANIMALS.append(new_animal)
    return new_animal


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
