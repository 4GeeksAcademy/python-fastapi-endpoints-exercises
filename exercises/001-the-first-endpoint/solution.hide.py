from fastapi import FastAPI

app = FastAPI(title="Refugio Canela")


@app.get("/")
def get_shelter():
    return {"name": "Refugio Canela", "city": "Segovia"}


@app.get("/hours")
def get_hours():
    return {"opens": "10:00", "closes": "18:00"}


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
