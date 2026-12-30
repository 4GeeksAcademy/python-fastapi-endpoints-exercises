# `002` One Animal

You won't write one endpoint for each animal. A part of the path can change:

```python
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")
```

- `{book_id}` is a **path parameter**. With `/books/7`, the function receives `book_id=7`.
- `int` says that it has to be a whole number. FastAPI checks it before it calls your function.
- `HTTPException` stops the function and sends that code, with the message in `detail`.

**`404`** means "this doesn't exist". The request was well written, but there isn't any book with that number.

**`422`** means "I understand the request, but its data isn't valid". FastAPI sends it alone when somebody asks for `/books/seven`.

## 📝 Instructions:

`GET /animals` is already written.

1. Write `GET /animals/{animal_id}`. It returns the animal with that `id`.

2. If there isn't any, it answers with `404` and the message `Animal not found`.

3. Try it at `/docs` with `2`, with `99` and with a text.

## 📎 Expected result:

| Request | Code | Body |
| ------- | ---- | ---- |
| `GET /animals/2` | `200` | `{"id": 2, "name": "Luna", "kind": "cat", "age": 3}` |
| `GET /animals/99` | `404` | `{"detail": "Animal not found"}` |
| `GET /animals/luna` | `422` | It says that it has to be a whole number |

## 💡 Hints:

+ Is the `id` the position in the list? Look at the data: a number is missing, because that animal has already found a home.

+ If you `return` a text such as "not found", the code is still `200`. The other program would think that everything is right.

+ `/docs` doesn't let you send a text in this parameter. Write the address in the browser instead.
