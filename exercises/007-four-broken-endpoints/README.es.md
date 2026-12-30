# `007` Cuatro endpoints rotos

Bruno puso la API en Internet, y esta semana han llegado cuatro mensajes. El código no se detiene con ningún error. Solo hace algo que no debería.

> 1. "Ayer **Toby apareció como adoptado**, y nadie había tocado nada. Mi navegador había abierto el enlace por adelantado, para ir más rápido."
>
> 2. "Nuestra pantalla de recepción solo dice 'Guardado' cuando recibe un `201`. Con una visita nueva no lo dice nunca, aunque **la visita está en la lista**."
>
> 3. "Alguien ha cambiado su visita, y ahora son **menos 3 personas**. En otra visita hay 200."
>
> 4. "He abierto la lista de visitas y veo **los teléfonos de todo el mundo**."

Hay un problema en cada endpoint. Esto es lo que tiene que hacer la API:

| Endpoint | Qué hace | Códigos |
| -------- | -------- | ------- |
| `POST /animals/{animal_id}/adopt` | Marca un animal como adoptado y lo devuelve | `200`, `404` |
| `POST /visits` | Crea una visita de 1 a 6 personas | `201`, `422` |
| `PUT /visits/{visit_id}` | Cambia el número de personas, de 1 a 6 | `200`, `404`, `422` |
| `GET /visits` | Devuelve las visitas, sin los teléfonos | `200` |

Verás un código nuevo. **`405`** significa "esta ruta existe, pero no con este método".

## 📝 Instrucciones:

1. Arranca el servidor y busca cada problema en `/docs` antes de leer el código.

2. Corrige los cuatro en `app.py`. Cambia solo lo necesario: cada uno se resuelve con una o dos líneas, y ningún endpoint tiene que desaparecer.

3. Vuelve a `/docs` y prueba cada uno otra vez.

## 📎 Resultado esperado:

| Petición | Antes | Después |
| -------- | ----- | ------- |
| Marcar a Toby como adoptado con `GET` | `200` | `405` |
| Marcar a Toby como adoptado con `POST` | `405` | `200` |
| Una visita nueva | `200` | `201` |
| Cambiar una visita a -3 personas | `200` | `422` |
| La lista de visitas | Con teléfonos | Sin ellos |

## 💡 Pistas:

+ Un navegador o un buscador pueden repetir un `GET` o hacerlo por adelantado. Por eso nunca cambia nada.

+ En el mensaje 3, dos modelos reciben un número de personas. ¿Lo comprueban los dos?

+ En el mensaje 4, el modelo para la respuesta ya existe. ¿Quién lo usa?
