<!-- hide -->

# 🐍 FastAPI Endpoints at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 8 auto-graded exercises

A website, a screen and an app need the same data. Learn to write the API that gives it to them: what comes in, what comes out, and which code says how it went.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Write an endpoint, start the server and try it at `/docs` |
| `002-003` | Path parameters and query parameters |
| `004-005` | Input and output models: check what comes in, and choose what comes out |
| `006` | Change and delete |
| `007` | Correct four broken endpoints |
| `008` | Write a complete API |

- **Difficulty:** intermediate
- **Duration:** about 3 hours
- **Before you start:** you need functions, lists, dictionaries and models with Pydantic. You don't need to know HTTP.

You don't need a key or a database.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-fastapi-endpoints-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock fastapi==0.170.6 uvicorn==0.58.0 httpx2==2.18.4
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises.git
cd python-fastapi-endpoints-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the starter code. You write your answer here.
3. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Start the server with `python -m uvicorn app:app --reload`, from the folder of the exercise, and click **Test** to grade it.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-fastapi-endpoints-exercises/issues/new).
