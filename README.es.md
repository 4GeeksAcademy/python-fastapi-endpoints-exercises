<!-- hide -->

# 🐍 Endpoints con FastAPI en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos

Una web, una pantalla y una app necesitan los mismos datos. Aprende a escribir la API que se los da: qué entra, qué sale y qué código dice cómo ha ido.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Escribir un endpoint, arrancar el servidor y probarlo en `/docs` |
| `002-003` | Parámetros de ruta y parámetros de consulta |
| `004-005` | Modelos de entrada y de salida: comprobar lo que entra y elegir lo que sale |
| `006` | Cambiar y borrar |
| `007` | Corregir cuatro endpoints rotos |
| `008` | Escribir una API completa |

- **Dificultad:** intermedia
- **Duración:** unas 3 horas
- **Antes de empezar:** necesitas funciones, listas, diccionarios y modelos con Pydantic. No necesitas saber HTTP.

No necesitas clave ni base de datos.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-fastapi-endpoints-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock fastapi==0.170.6 uvicorn==0.58.0 httpx2==2.18.4
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises.git
cd python-fastapi-endpoints-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el código inicial. Escribes tu respuesta aquí.
3. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Arranca el servidor con `python -m uvicorn app:app --reload`, desde la carpeta del ejercicio, y haz clic en **Test** para evaluarlo.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/issues/new).
