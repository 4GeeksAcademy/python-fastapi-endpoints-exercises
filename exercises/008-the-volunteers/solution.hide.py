from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Refugio Canela: volunteers")

SHIFTS = []


class ShiftIn(BaseModel):
    volunteer: str = Field(min_length=1)
    day: Literal["saturday", "sunday"]
    hours: int = Field(ge=1, le=8)
    phone: str = Field(min_length=1)


class ShiftOut(BaseModel):
    id: int
    volunteer: str
    day: str
    hours: int


def find_shift(shift_id: int) -> dict:
    """Return the shift with that id, or answer 404."""
    for shift in SHIFTS:
        if shift["id"] == shift_id:
            return shift
    raise HTTPException(status_code=404, detail="Shift not found")


@app.get("/shifts", response_model=list[ShiftOut])
def list_shifts(day: str | None = None):
    return [shift for shift in SHIFTS if day is None or shift["day"] == day]


@app.get("/shifts/{shift_id}", response_model=ShiftOut)
def get_shift(shift_id: int):
    return find_shift(shift_id)


@app.post("/shifts", status_code=201, response_model=ShiftOut)
def create_shift(shift: ShiftIn):
    new_id = max((row["id"] for row in SHIFTS), default=0) + 1
    new_shift = {"id": new_id, **shift.model_dump()}
    SHIFTS.append(new_shift)
    return new_shift


@app.put("/shifts/{shift_id}", response_model=ShiftOut)
def replace_shift(shift_id: int, new_data: ShiftIn):
    shift = find_shift(shift_id)
    shift.update(new_data.model_dump())
    return shift


@app.delete("/shifts/{shift_id}", status_code=204)
def delete_shift(shift_id: int):
    SHIFTS.remove(find_shift(shift_id))


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
