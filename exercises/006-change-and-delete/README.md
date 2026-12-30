# `006` Change and Delete

Toby had a birthday, and Luna has found a home. There are two methods left:

| Method | What it means | Example |
| ------ | ------------- | ------- |
| **`PUT`** | "Replace this with the data that I send you" | `PUT /animals/1` |
| **`DELETE`** | "Delete this" | `DELETE /animals/2` |

`PUT` brings the **complete** animal in its body, not only what changes. That's why it can use the same model as `POST`. The `id` is in the path, and it never changes.

When you delete something, there is nothing to return:

**`204`** means "done, and there is no body". The function doesn't have `return`:

```python
@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    BOOKS.remove(find_book(book_id))
```

You can only change or delete something that exists. In the other cases, the answer is `404`, as in exercise `002`. Now there are three endpoints that need the same search, so it's in one function: `find_animal`.

## 📝 Instructions:

`find_animal` is already written. It returns the animal, or it answers with `404`.

1. Write `PUT /animals/{animal_id}`. It replaces the data of the animal, keeps its `id` and returns it with `200`.

2. Write `DELETE /animals/{animal_id}`. It deletes the animal and answers with `204`.

## 📎 Expected result:

| Request | Code | What happens |
| ------- | ---- | ------------ |
| `PUT /animals/1` with `age` 8 | `200` | Toby is 8, and he is still in the first position |
| `PUT /animals/99` | `404` | Nothing |
| `DELETE /animals/2` | `204` | Luna isn't in the list |
| `DELETE /animals/2` again | `404` | Nothing |

## 💡 Hints:

+ `animal.update(other_dictionary)` changes the values of a dictionary, and leaves the rest.

+ The endpoint has two parameters: `animal_id`, which comes from the path, and a model, which comes from the body.

+ In `find_animal` there is an `HTTPException`. It also stops the function that called it, so you don't need any `if`.
