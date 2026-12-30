# `001` El primer endpoint

Esta es una API completa con un endpoint:

```python
from fastapi import FastAPI

app = FastAPI(title="City library")


@app.get("/books")
def list_books():
    return ["Momo", "Matilda"]
```

- `app` es el programa. El servidor busca ese nombre.
- `@app.get("/books")` dice: "cuando llegue una petición `GET` a `/books`, usa esta función".
- Lo que devuelve la función se envía como JSON. Sirven un diccionario, una lista o un texto.

**`GET`** significa "dame estos datos". Nunca cambia nada.

**`200`** significa "todo está bien". FastAPI lo envía cuando no dices otra cosa.

## 📝 Instrucciones:

1. En `app.py`, cambia el título del programa a `Refugio Canela`.

2. Escribe el endpoint `GET /`. Devuelve un diccionario con el nombre del refugio en `name`, `Refugio Canela`, y su ciudad en `city`, `Segovia`.

3. Escribe el endpoint `GET /hours`. Devuelve `opens`, con `10:00`, y `closes`, con `18:00`.

4. Arranca el servidor. Abre una terminal, ve a la carpeta del ejercicio y ejecútalo:

```bash
cd exercises/001-the-first-endpoint
python -m uvicorn app:app --reload
```

5. Abre la página `/docs`:

   - **En tu ordenador:** abre `http://127.0.0.1:8000/docs`.
   - **En Codespaces:** abre la pestaña **Ports**, busca el puerto `8000` y pulsa el globo para abrirlo en el navegador. Después escribe `/docs` al final de la dirección.

6. En `/docs`, abre `GET /hours`, pulsa **Try it out** y después **Execute**. Busca el código y el cuerpo de la respuesta.

7. Para detener el servidor, pulsa `Ctrl + C` en su terminal.

## 📎 Resultado esperado:

En `/docs`, `GET /hours` responde con el código `200` y este cuerpo:

```json
{
  "opens": "10:00",
  "closes": "18:00"
}
```

## 💡 Pistas:

+ `app:app` significa "en el archivo `app.py`, la variable `app`". Con `--reload`, el servidor arranca otra vez cada vez que guardas.

+ Sin `/docs` en la dirección, ves la respuesta de `GET /`. FastAPI crea la página `/docs` por ti, a partir de tu código.

+ ¿Dice "address already in use"? Hay otro servidor en marcha. Detenlo con `Ctrl + C`: necesitas uno en cada ejercicio, no dos a la vez.

+ Prueba una dirección que no existe, como `/cats`. La respuesta tiene el código `404`: "aquí no hay nada".
