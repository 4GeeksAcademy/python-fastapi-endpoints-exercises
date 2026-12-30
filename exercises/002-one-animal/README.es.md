# `002` Un animal

No vas a escribir un endpoint para cada animal. Una parte de la ruta puede cambiar:

```python
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")
```

- `{book_id}` es un **parámetro de ruta**. Con `/books/7`, la función recibe `book_id=7`.
- `int` dice que tiene que ser un número entero. FastAPI lo comprueba antes de llamar a tu función.
- `HTTPException` detiene la función y envía ese código, con el mensaje en `detail`.

**`404`** significa "esto no existe". La petición estaba bien escrita, pero no hay ningún libro con ese número.

**`422`** significa "entiendo la petición, pero sus datos no son válidos". FastAPI lo envía solo cuando alguien pide `/books/seven`.

## 📝 Instrucciones:

`GET /animals` ya está escrito.

1. Escribe `GET /animals/{animal_id}`. Devuelve el animal con ese `id`.

2. Si no hay ninguno, responde con `404` y el mensaje `Animal not found`.

3. Pruébalo en `/docs` con `2`, con `99` y con un texto.

## 📎 Resultado esperado:

| Petición | Código | Cuerpo |
| -------- | ------ | ------ |
| `GET /animals/2` | `200` | `{"id": 2, "name": "Luna", "kind": "cat", "age": 3}` |
| `GET /animals/99` | `404` | `{"detail": "Animal not found"}` |
| `GET /animals/luna` | `422` | Dice que tiene que ser un número entero |

## 💡 Pistas:

+ ¿El `id` es la posición en la lista? Mira los datos: falta un número, porque ese animal ya ha encontrado una casa.

+ Si haces `return` de un texto como "not found", el código sigue siendo `200`. El otro programa creería que todo está bien.

+ `/docs` no te deja enviar un texto en este parámetro. Escribe la dirección en el navegador.
