# `005` What Must Not Come Out

When somebody brings an animal, Bruno writes their phone number, in case he has questions. The program needs it. The website that everybody can see doesn't.

This function returns everything that it has:

```python
@app.get("/animals")
def list_animals():
    return ANIMALS
```

If the website doesn't show the phone number, is it enough? No. The number has already travelled, and anybody can see it in the tools of the browser. **What comes out is decided in the API.**

The solution is a second model, only for the answer:

```python
class BookOut(BaseModel):
    id: int
    title: str


@app.get("/books/{book_id}", response_model=BookOut)
```

With `response_model`, FastAPI sends **only** the fields of `BookOut`, although the function returns more. For a list, it's `response_model=list[BookOut]`.

| Model | What it's for |
| ----- | ------------- |
| `AnimalIn` | What has to come in. It has the phone number |
| `AnimalOut` | What can come out. It has the `id`, and not the phone number |

## 📝 Instructions:

1. Write the model `AnimalOut` with `id`, `name`, `kind` and `age`.

2. Use it in the **three** endpoints: the list, one animal, and the new one.

3. The phone number has to be still in `ANIMALS`. Bruno needs it.

## 📎 Expected result:

`GET /animals/1` answers with:

```json
{"id": 1, "name": "Toby", "kind": "dog", "age": 7}
```

## 💡 Hints:

+ Don't delete the phone number from the list, and don't build a dictionary by hand. Write the model, and let FastAPI choose the fields.

+ The person who sends a `POST` already knows the phone number. Why don't we return it to them? Because the answer can end in a log, in another screen or in another program.

+ At `/docs`, open an endpoint and look at "Responses". There you can see the fields that come out, before you try it.
