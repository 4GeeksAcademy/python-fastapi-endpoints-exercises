# `003` Busca algunos

Una persona pregunta: "¿Tenéis perros?". No quiere un animal, ni todos, sino algunos. Para eso están los **parámetros de consulta**, que van al final de la dirección, después de `?`:

```text
/books?language=es&limit=5
```

En FastAPI, un parámetro de la función que no está en la ruta es un parámetro de consulta:

```python
@app.get("/books")
def list_books(language: str | None = None, limit: int = 20):
    ...
```

- `language` puede faltar: vale `None`, y no hay filtro.
- `limit` también puede faltar: vale `20`.

| | Parámetro de ruta | Parámetro de consulta |
| --- | --- | --- |
| Ejemplo | `/animals/2` | `/animals?kind=dog` |
| Dice | **Cuál** | **Cómo** quieres la lista |
| ¿Puede faltar? | No | Sí, si tiene un valor por defecto |
| Si no hay nada | `404` | `200` y una lista vacía |

La última línea es importante: pedir conejos cuando no hay ninguno no es un error. La respuesta es una lista sin conejos.

## 📝 Instrucciones:

Completa `GET /animals`:

1. `kind` es opcional. Si llega, devuelve solo los animales de esa especie.

2. `limit` es un número entero, y vale `10` si falta. Devuelve ese número de animales como máximo.

3. Se pueden usar los dos juntos: primero el filtro y después el límite.

4. No cambies la lista `ANIMALS`.

## 📎 Resultado esperado:

| Petición | Nombres |
| -------- | ------- |
| `GET /animals` | Toby, Luna, Pipo, Nala, Rocky |
| `GET /animals?kind=dog` | Toby, Nala, Rocky |
| `GET /animals?kind=dog&limit=2` | Toby, Nala |
| `GET /animals?kind=bird` | Ninguno: `[]` |

## 💡 Pistas:

+ En `/docs`, cada parámetro tiene su casilla. Mira la dirección que crea en "Request URL".

+ Con `limit=2`, `animals[:2]` te da los dos primeros.

+ ¿Solo te sale Toby con `kind=dog&limit=2`? Has aplicado el límite antes que el filtro.
