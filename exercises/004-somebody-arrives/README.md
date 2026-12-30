# `004` Somebody Arrives

A new dog has arrived. Now the data travels in the other direction: the request brings it in its **body**.

**`POST`** means "create something new with this data".

**`201`** means "created". It's better than `200`, because it says what has happened.

You already know Pydantic. In FastAPI, a model as a parameter is the body of the request:

```python
class BookIn(BaseModel):
    title: str = Field(min_length=1)
    language: Literal["en", "es"]
    pages: int = Field(ge=1)


@app.post("/books", status_code=201)
def create_book(book: BookIn):
    new_book = {"id": 8, **book.model_dump()}
    BOOKS.append(new_book)
    return new_book
```

If the data isn't valid, FastAPI answers with `422`, says which field is wrong, and **doesn't call your function**. You don't have to write any `if`.

`BookIn` doesn't have `id`: the program decides it, not the person who sends the data.

## 📝 Instructions:

1. Complete the model `AnimalIn`:

| Field | What is valid |
| ----- | ------------- |
| `name` | A text with 1 character at least |
| `kind` | `dog`, `cat` or `rabbit` |
| `age` | A whole number, 0 or more |

2. Write `POST /animals`. It creates the animal, saves it in `ANIMALS` and returns it with its `id` and the code `201`.

3. The new `id` is the highest one of the list plus 1. If the list is empty, it's 1.

## 📎 Expected result:

With this body:

```json
{"name": "Kira", "kind": "dog", "age": 4}
```

The code is `201`, and the answer is:

```json
{"id": 5, "name": "Kira", "kind": "dog", "age": 4}
```

With `"age": -4`, the code is `422`, and the list doesn't change.

## 💡 Hints:

+ `len(ANIMALS) + 1` gives 4, and there is already an animal with that `id`.

+ `max(numbers, default=0)` returns 0 when there isn't any number.

+ At `/docs`, create an animal and then use `GET /animals`. Is it there? Now save `app.py` and look again. The server has started again, and the list too.
