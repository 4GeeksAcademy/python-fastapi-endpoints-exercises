# `005` Lo que no debe salir

Cuando alguien trae un animal, Bruno apunta su teléfono, por si tiene preguntas. El programa lo necesita. La web que puede ver todo el mundo, no.

Esta función devuelve todo lo que tiene:

```python
@app.get("/animals")
def list_animals():
    return ANIMALS
```

Si la web no muestra el teléfono, ¿es suficiente? No. El número ya ha viajado, y cualquiera puede verlo en las herramientas del navegador. **Lo que sale se decide en la API.**

La solución es un segundo modelo, solo para la respuesta:

```python
class BookOut(BaseModel):
    id: int
    title: str


@app.get("/books/{book_id}", response_model=BookOut)
```

Con `response_model`, FastAPI envía **solo** los campos de `BookOut`, aunque la función devuelva más. Para una lista, es `response_model=list[BookOut]`.

| Modelo | Para qué sirve |
| ------ | -------------- |
| `AnimalIn` | Lo que tiene que entrar. Lleva el teléfono |
| `AnimalOut` | Lo que puede salir. Lleva el `id`, y no el teléfono |

## 📝 Instrucciones:

1. Escribe el modelo `AnimalOut` con `id`, `name`, `kind` y `age`.

2. Úsalo en los **tres** endpoints: la lista, un animal y el nuevo.

3. El teléfono tiene que seguir en `ANIMALS`. Bruno lo necesita.

## 📎 Resultado esperado:

`GET /animals/1` responde con:

```json
{"id": 1, "name": "Toby", "kind": "dog", "age": 7}
```

## 💡 Pistas:

+ No borres el teléfono de la lista ni construyas un diccionario a mano. Escribe el modelo y deja que FastAPI elija los campos.

+ La persona que envía un `POST` ya sabe el teléfono. ¿Por qué no se lo devolvemos? Porque la respuesta puede acabar en un log, en otra pantalla o en otro programa.

+ En `/docs`, abre un endpoint y mira "Responses". Ahí se ven los campos que salen, antes de probarlo.
