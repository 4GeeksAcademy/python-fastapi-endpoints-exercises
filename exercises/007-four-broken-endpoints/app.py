from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Refugio Canela")

ANIMALS = [
    {"id": 1, "name": "Toby", "adopted": False},
    {"id": 2, "name": "Luna", "adopted": False},
]
VISITS = [
    {"id": 1, "name": "Marta", "people": 2, "phone": "555 0111"},
    {"id": 2, "name": "Iker", "people": 4, "phone": "555 0112"},
]


class VisitIn(BaseModel):
    name: str = Field(min_length=1)
    people: int = Field(ge=1, le=6)
    phone: str


class PeopleIn(BaseModel):
    people: int


class VisitOut(BaseModel):
    id: int
    name: str
    people: int


def find(rows: list[dict], row_id: int) -> dict:
    """Return the row with that id, or answer 404."""
    for row in rows:
        if row["id"] == row_id:
            return row
    raise HTTPException(status_code=404, detail="Not found")


@app.get("/animals/{animal_id}/adopt")
def adopt_animal(animal_id: int):
    animal = find(ANIMALS, animal_id)
    animal["adopted"] = True
    return animal


@app.post("/visits", response_model=VisitOut)
def create_visit(visit: VisitIn):
    new_id = max((row["id"] for row in VISITS), default=0) + 1
    new_visit = {"id": new_id, **visit.model_dump()}
    VISITS.append(new_visit)
    return new_visit


@app.put("/visits/{visit_id}", response_model=VisitOut)
def change_people(visit_id: int, data: PeopleIn):
    visit = find(VISITS, visit_id)
    visit["people"] = data.people
    return visit


@app.get("/visits")
def list_visits():
    return VISITS


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
