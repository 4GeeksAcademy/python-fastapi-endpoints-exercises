from fastapi import FastAPI

app = FastAPI(title="Refugio Canela: volunteers")

SHIFTS = []

# Write the models and the five endpoints here


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
