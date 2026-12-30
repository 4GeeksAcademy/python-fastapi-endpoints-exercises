# `003` Look for Some

A person asks: "Do you have dogs?". They don't want one animal or all of them, but some. For that there are **query parameters**, which go at the end of the address, after `?`:

```text
/books?language=es&limit=5
```

In FastAPI, a parameter of the function that isn't in the path is a query parameter:

```python
@app.get("/books")
def list_books(language: str | None = None, limit: int = 20):
    ...
```

- `language` can be missing: it's `None`, and there is no filter.
- `limit` can be missing too: it's `20`.

| | Path parameter | Query parameter |
| --- | --- | --- |
| Example | `/animals/2` | `/animals?kind=dog` |
| It says | **Which one** | **How** you want the list |
| Can it be missing? | No | Yes, if it has a value by default |
| If there is nothing | `404` | `200` and an empty list |

The last line is important: asking for rabbits when there aren't any isn't a mistake. The answer is a list without rabbits.

## 📝 Instructions:

Complete `GET /animals`:

1. `kind` is optional. If it arrives, return only the animals of that kind.

2. `limit` is a whole number, and it's `10` if it's missing. Return that number of animals at most.

3. The two can be used together: first the filter, and then the limit.

4. Don't change the list `ANIMALS`.

## 📎 Expected result:

| Request | Names |
| ------- | ----- |
| `GET /animals` | Toby, Luna, Pipo, Nala, Rocky |
| `GET /animals?kind=dog` | Toby, Nala, Rocky |
| `GET /animals?kind=dog&limit=2` | Toby, Nala |
| `GET /animals?kind=bird` | None: `[]` |

## 💡 Hints:

+ At `/docs`, each parameter has its own box. Look at the address that it creates in "Request URL".

+ With `limit=2`, `animals[:2]` gives you the first two.

+ Do you get only Toby with `kind=dog&limit=2`? You have applied the limit before the filter.
