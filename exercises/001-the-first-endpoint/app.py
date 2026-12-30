from fastapi import FastAPI

app = FastAPI(title="My API")

# Write GET / and GET /hours here


if __name__ == "__main__":
    print("To start the server: python -m uvicorn app:app --reload")
