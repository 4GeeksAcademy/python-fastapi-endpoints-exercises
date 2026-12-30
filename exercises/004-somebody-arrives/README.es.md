# `004` Llega alguien

Ha llegado una perra nueva. Ahora los datos viajan en la otra dirección: la petición los trae en su **cuerpo**.

**`POST`** significa "crea algo nuevo con estos datos".

**`201`** significa "creado". Es mejor que `200`, porque dice qué ha pasado.

Ya conoces Pydantic. En FastAPI, un modelo como parámetro es el cuerpo de la petición:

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

Si los datos no son válidos, FastAPI responde con `422`, dice qué campo está mal y **no llama a tu función**. No tienes que escribir ningún `if`.

`BookIn` no tiene `id`: lo decide el programa, no la persona que envía los datos.

## 📝 Instrucciones:

1. Completa el modelo `AnimalIn`:

| Campo | Qué es válido |
| ----- | ------------- |
| `name` | Un texto de 1 carácter como mínimo |
| `kind` | `dog`, `cat` o `rabbit` |
| `age` | Un número entero, 0 o más |

2. Escribe `POST /animals`. Crea el animal, lo guarda en `ANIMALS` y lo devuelve con su `id` y el código `201`.

3. El `id` nuevo es el más alto de la lista más 1. Si la lista está vacía, es 1.

## 📎 Resultado esperado:

Con este cuerpo:

```json
{"name": "Kira", "kind": "dog", "age": 4}
```

El código es `201`, y la respuesta es:

```json
{"id": 5, "name": "Kira", "kind": "dog", "age": 4}
```

Con `"age": -4`, el código es `422`, y la lista no cambia.

## 💡 Pistas:

+ `len(ANIMALS) + 1` da 4, y ya hay un animal con ese `id`.

+ `max(numbers, default=0)` devuelve 0 cuando no hay ningún número.

+ En `/docs`, crea un animal y después usa `GET /animals`. ¿Está ahí? Ahora guarda `app.py` y mira otra vez. El servidor ha arrancado de nuevo, y la lista también.
