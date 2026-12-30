from typing import Literal

from fastapi import FastAPI, HTTPException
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


def find_animal(animal_id: int) -> dict:
    """Return the animal with that id, or answer 404."""
    for animal in ANIMALS:
        if animal["id"] == animal_id:
            return animal
    raise HTTPException(status_code=404, detail="Animal not found")


@app.get("/animals")
def list_animals():
    return ANIMALS


@app.get("/animals/{animal_id}")
def get_animal(animal_id: int):
    return find_animal(animal_id)


@app.put("/animals/{animal_id}")
def replace_animal(animal_id: int, new_data: AnimalIn):
    animal = find_animal(animal_id)
    animal.update(new_data.model_dump())
    return animal


@app.delete("/animals/{animal_id}", status_code=204)
def delete_animal(animal_id: int):
    ANIMALS.remove(find_animal(animal_id))


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
