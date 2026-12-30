# `000` Te damos la bienvenida a los endpoints con FastAPI

¡Nos entusiasma mucho tenerte aquí! 🎉

**Refugio Canela** es un pequeño refugio de animales. Sus animales están en un programa que solo funciona en el ordenador de Bruno, que se encarga de todo. Cuando alguien llama para preguntar si Toby sigue allí, Bruno tiene que ir al ordenador y mirarlo.

Quiere una web, una pantalla en la recepción y, algún día, una app. Las tres necesitan los mismos datos. En lugar de escribir el programa tres veces, escribirás una **API**: un programa que espera peticiones de otros programas y las responde.

## Cómo hablan dos programas

Usan **HTTP**, el mismo lenguaje que tu navegador. Siempre hay dos partes:

| La petición dice | Ejemplo |
| ---------------- | ------- |
| **Método:** qué quieres hacer | `GET`, que significa "dame" |
| **Ruta:** con qué | `/animals/3`, el animal número 3 |
| **Cuerpo:** los datos que envías, si hacen falta | `{"name": "Toby"}` |

| La respuesta dice | Ejemplo |
| ----------------- | ------- |
| **Código de estado:** un número que dice cómo ha ido | `200`, todo está bien |
| **Cuerpo:** los datos, en JSON | `{"id": 3, "name": "Toby"}` |

Un método y una ruta juntos son un **endpoint**: `GET /animals/3`. En **FastAPI**, cada endpoint es una función de Python.

No tienes que aprenderte ninguna lista de memoria. Explicaremos cada método y cada código cuando lo necesites.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Escribir un endpoint y probarlo en el navegador |
| `002-003` | Pedir un animal y buscar algunos |
| `004-005` | Recibir datos, comprobarlos y elegir lo que sale |
| `006` | Cambiar y borrar |
| `007` | Encontrar qué está mal en cuatro endpoints |
| `008` | Escribir una API completa |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones y mira el resultado esperado.
2. Escribe tu código en `app.py`.
3. **Arranca el servidor** en la terminal y prueba tus endpoints en `/docs`. En `001` verás cómo.
4. Haz clic en **Test** y repite hasta que pasen todos los tests.

El botón **Run** no arranca el servidor: solo te recuerda el comando. Los tests tampoco lo necesitan.

No necesitas clave ni base de datos. Los datos están en una lista, así que se pierden cuando el servidor se detiene. Aquí no pasa nada.

Escribe tú el código: es la forma de aprender qué hace cada pieza. Si te atascas, pide a un asistente de IA una explicación, no la solución. Por ejemplo: `¿Qué diferencia hay entre un parámetro de ruta y uno de consulta? No escribas mi endpoint.`

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
