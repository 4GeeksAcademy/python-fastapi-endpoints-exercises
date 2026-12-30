# `000` Welcome to FastAPI Endpoints

We are very excited to have you here! 🎉

**Refugio Canela** is a small animal shelter. Its animals are in a program that only runs on the computer of Bruno, who takes care of everything. When somebody calls to ask if Toby is still there, Bruno has to go to the computer and look.

He wants a website, a screen in the reception and, one day, an app. The three need the same data. Instead of writing the program three times, you'll write one **API**: a program that waits for requests from other programs, and answers them.

## How two programs talk

They use **HTTP**, the same language as your browser. There are always two parts:

| The request says | Example |
| ---------------- | ------- |
| **Method:** what you want to do | `GET`, which means "give me" |
| **Path:** with what | `/animals/3`, animal number 3 |
| **Body:** the data that you send, if it's necessary | `{"name": "Toby"}` |

| The answer says | Example |
| --------------- | ------- |
| **Status code:** a number that says how it went | `200`, everything is right |
| **Body:** the data, in JSON | `{"id": 3, "name": "Toby"}` |

A method and a path together are an **endpoint**: `GET /animals/3`. In **FastAPI**, each endpoint is a Python function.

You don't have to learn any list by heart. We'll explain each method and each code when you need it.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001` | Write an endpoint and try it in the browser |
| `002-003` | Ask for one animal, and look for some of them |
| `004-005` | Receive data, check it, and choose what comes out |
| `006` | Change and delete |
| `007` | Find what is wrong in four endpoints |
| `008` | Write a complete API |

## How to work on each exercise

1. Read the instructions and look at the expected result.
2. Write your code in `app.py`.
3. **Start the server** in the terminal, and try your endpoints at `/docs`. In `001` you'll see how.
4. Click **Test** and iterate until every test passes.

The button **Run** doesn't start the server: it only reminds you of the command. The tests don't need it either.

You don't need a key or a database. The data is in a list, so it's lost when the server stops. That's fine here.

Write the code yourself: it's the way to learn what each piece does. If you're stuck, ask an AI assistant for an explanation, not for the solution. For example: `What is the difference between a path parameter and a query parameter? Don't write my endpoint.`

Click **Next →** in the top right corner when you are ready.
