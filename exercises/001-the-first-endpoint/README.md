# `001` The First Endpoint

This is a complete API with one endpoint:

```python
from fastapi import FastAPI

app = FastAPI(title="City library")


@app.get("/books")
def list_books():
    return ["Momo", "Matilda"]
```

- `app` is the program. The server looks for that name.
- `@app.get("/books")` says: "when a `GET` request arrives at `/books`, use this function".
- What the function returns is sent as JSON. A dictionary, a list or a text are fine.

**`GET`** means "give me this data". It never changes anything.

**`200`** means "everything is right". FastAPI sends it when you don't say anything else.

## 📝 Instructions:

1. In `app.py`, change the title of the program to `Refugio Canela`.

2. Write the endpoint `GET /`. It returns a dictionary with the `name` of the shelter, `Refugio Canela`, and its `city`, `Segovia`.

3. Write the endpoint `GET /hours`. It returns `opens`, with `10:00`, and `closes`, with `18:00`.

4. Start the server. Open a terminal, go to the folder of the exercise and run it:

```bash
cd exercises/001-the-first-endpoint
python -m uvicorn app:app --reload
```

5. Open the page `/docs`:

   - **On your computer:** open `http://127.0.0.1:8000/docs`.
   - **In Codespaces:** open the tab **Ports**, look for the port `8000` and click the globe to open it in the browser. Then write `/docs` at the end of the address.

6. In `/docs`, open `GET /hours`, click **Try it out** and then **Execute**. Look for the code and the body of the answer.

7. To stop the server, press `Ctrl + C` in its terminal.

## 📎 Expected result:

In `/docs`, `GET /hours` answers with the code `200` and this body:

```json
{
  "opens": "10:00",
  "closes": "18:00"
}
```

## 💡 Hints:

+ `app:app` means "in the file `app.py`, the variable `app`". With `--reload`, the server starts again each time that you save.

+ Without `/docs` in the address, you see the answer of `GET /`. FastAPI creates the page `/docs` for you, with your code.

+ Does it say "address already in use"? There is another server running. Stop it with `Ctrl + C`: you need one for each exercise, not two at the same time.

+ Try an address that doesn't exist, such as `/cats`. The answer has the code `404`: "there is nothing here".
