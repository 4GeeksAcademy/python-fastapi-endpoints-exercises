# `008` The Volunteers

Every weekend, volunteers come to walk the dogs. Bruno writes the shifts on a paper on the fridge, and on Saturday nobody knew who was coming.

Now you write the complete API. You have already done all the pieces.

## A shift

| Field | What is valid | Does it come out? |
| ----- | ------------- | ----------------- |
| `id` | The program decides it: the highest one plus 1 | Yes |
| `volunteer` | A text with 1 character at least | Yes |
| `day` | `saturday` or `sunday` | Yes |
| `hours` | A whole number, from 1 to 8 | Yes |
| `phone` | A text with 1 character at least | **No**, never |

## The endpoints

| Endpoint | What it does | Codes |
| -------- | ------------ | ----- |
| `GET /shifts` | All the shifts. With `?day=sunday`, only the ones of that day | `200` |
| `GET /shifts/{shift_id}` | One shift | `200`, `404` |
| `POST /shifts` | It creates a shift | `201`, `422` |
| `PUT /shifts/{shift_id}` | It replaces a shift, and keeps its `id` | `200`, `404`, `422` |
| `DELETE /shifts/{shift_id}` | It deletes a shift | `204`, `404` |

The message of `404` is always `Shift not found`.

## 📝 Instructions:

1. Write the API in `app.py`. The shifts are in the list `SHIFTS`, which begins empty.

2. Go one by one: write an endpoint, try it at `/docs` and continue with the next one.

3. Before you click **Test**, do this tour at `/docs`: create two shifts, look for the ones of Sunday, change one, delete the other, and ask for it again.

## 📎 Expected result:

| Step | Request | Code |
| ---- | ------- | ---- |
| 1 | `POST /shifts` with Ada, `saturday`, 3 hours | `201`, with the `id` 1 |
| 2 | `POST /shifts` with Leo, `sunday`, 2 hours | `201`, with the `id` 2 |
| 3 | `GET /shifts?day=sunday` | `200`, only Leo |
| 4 | `PUT /shifts/1` with 4 hours | `200` |
| 5 | `DELETE /shifts/2` | `204` |
| 6 | `GET /shifts/2` | `404` |

## 💡 Hints:

+ Begin with the two models: what comes in and what comes out.

+ Three endpoints have to find a shift. Write that search once.

+ Look at which model each endpoint uses at `/docs`, in "Responses". If you see `phone`, a `response_model` is missing.
