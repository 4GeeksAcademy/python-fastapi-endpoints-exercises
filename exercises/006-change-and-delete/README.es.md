# `006` Cambia y borra

Toby ha cumplido años, y Luna ha encontrado una casa. Quedan dos métodos:

| Método | Qué significa | Ejemplo |
| ------ | ------------- | ------- |
| **`PUT`** | "Sustituye esto por los datos que te envío" | `PUT /animals/1` |
| **`DELETE`** | "Borra esto" | `DELETE /animals/2` |

`PUT` trae en su cuerpo el animal **completo**, no solo lo que cambia. Por eso puede usar el mismo modelo que `POST`. El `id` está en la ruta y no cambia nunca.

Cuando borras algo, no hay nada que devolver:

**`204`** significa "hecho, y no hay cuerpo". La función no tiene `return`:

```python
@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    BOOKS.remove(find_book(book_id))
```

Solo puedes cambiar o borrar algo que existe. En los demás casos, la respuesta es `404`, como en el ejercicio `002`. Ahora son tres los endpoints que necesitan la misma búsqueda, así que está en una función: `find_animal`.

## 📝 Instrucciones:

`find_animal` ya está escrita. Devuelve el animal o responde con `404`.

1. Escribe `PUT /animals/{animal_id}`. Sustituye los datos del animal, conserva su `id` y lo devuelve con `200`.

2. Escribe `DELETE /animals/{animal_id}`. Borra el animal y responde con `204`.

## 📎 Resultado esperado:

| Petición | Código | Qué pasa |
| -------- | ------ | -------- |
| `PUT /animals/1` con `age` 8 | `200` | Toby tiene 8 años y sigue en la primera posición |
| `PUT /animals/99` | `404` | Nada |
| `DELETE /animals/2` | `204` | Luna no está en la lista |
| `DELETE /animals/2` otra vez | `404` | Nada |

## 💡 Pistas:

+ `animal.update(other_dictionary)` cambia los valores de un diccionario y deja el resto.

+ El endpoint tiene dos parámetros: `animal_id`, que viene de la ruta, y un modelo, que viene del cuerpo.

+ En `find_animal` hay un `HTTPException`. También detiene a la función que la llamó, así que no necesitas ningún `if`.
