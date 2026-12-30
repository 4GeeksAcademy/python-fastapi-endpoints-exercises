# `008` El voluntariado

Cada fin de semana vienen personas voluntarias a pasear a los perros. Bruno escribe los turnos en un papel en la nevera, y el sábado nadie sabía quién venía.

Ahora escribes tú la API completa. Ya has hecho todas las piezas.

## Un turno

| Campo | Qué es válido | ¿Sale? |
| ----- | ------------- | ------ |
| `id` | Lo decide el programa: el más alto más 1 | Sí |
| `volunteer` | Un texto de 1 carácter como mínimo | Sí |
| `day` | `saturday` o `sunday` | Sí |
| `hours` | Un número entero, de 1 a 8 | Sí |
| `phone` | Un texto de 1 carácter como mínimo | **No**, nunca |

## Los endpoints

| Endpoint | Qué hace | Códigos |
| -------- | -------- | ------- |
| `GET /shifts` | Todos los turnos. Con `?day=sunday`, solo los de ese día | `200` |
| `GET /shifts/{shift_id}` | Un turno | `200`, `404` |
| `POST /shifts` | Crea un turno | `201`, `422` |
| `PUT /shifts/{shift_id}` | Sustituye un turno y conserva su `id` | `200`, `404`, `422` |
| `DELETE /shifts/{shift_id}` | Borra un turno | `204`, `404` |

El mensaje de `404` es siempre `Shift not found`.

## 📝 Instrucciones:

1. Escribe la API en `app.py`. Los turnos están en la lista `SHIFTS`, que empieza vacía.

2. Ve uno por uno: escribe un endpoint, pruébalo en `/docs` y sigue con el siguiente.

3. Antes de pulsar **Test**, haz este recorrido en `/docs`: crea dos turnos, busca los del domingo, cambia uno, borra el otro y pídelo otra vez.

## 📎 Resultado esperado:

| Paso | Petición | Código |
| ---- | -------- | ------ |
| 1 | `POST /shifts` con Ada, `saturday`, 3 horas | `201`, con el `id` 1 |
| 2 | `POST /shifts` con Leo, `sunday`, 2 horas | `201`, con el `id` 2 |
| 3 | `GET /shifts?day=sunday` | `200`, solo Leo |
| 4 | `PUT /shifts/1` con 4 horas | `200` |
| 5 | `DELETE /shifts/2` | `204` |
| 6 | `GET /shifts/2` | `404` |

## 💡 Pistas:

+ Empieza por los dos modelos: lo que entra y lo que sale.

+ Tres endpoints tienen que encontrar un turno. Escribe esa búsqueda una sola vez.

+ Mira qué modelo usa cada endpoint en `/docs`, en "Responses". Si ves `phone`, falta un `response_model`.
