# `007` Four Broken Endpoints

Bruno put the API on the Internet, and this week four messages have arrived. The code doesn't stop with any error. It only does something that it shouldn't.

> 1. "Yesterday **Toby appeared as adopted**, and nobody had touched anything. My browser had opened the link in advance, to go faster."
>
> 2. "Our reception screen only says 'Saved' when it receives a `201`. With a new visit it never says it, although **the visit is in the list**."
>
> 3. "Somebody has changed their visit, and now they are **minus 3 people**. Another visit has 200."
>
> 4. "I opened the list of visits and I can see **the phone numbers of everybody**."

There is one problem in each endpoint. This is what the API has to do:

| Endpoint | What it does | Codes |
| -------- | ------------ | ----- |
| `POST /animals/{animal_id}/adopt` | It marks an animal as adopted, and returns it | `200`, `404` |
| `POST /visits` | It creates a visit of 1 to 6 people | `201`, `422` |
| `PUT /visits/{visit_id}` | It changes the number of people, from 1 to 6 | `200`, `404`, `422` |
| `GET /visits` | It returns the visits, without the phone numbers | `200` |

You'll see a new code. **`405`** means "this path exists, but not with this method".

## 📝 Instructions:

1. Start the server and look for each problem at `/docs` before you read the code.

2. Correct the four in `app.py`. Change only what is necessary: each one is solved with one or two lines, and no endpoint has to disappear.

3. Go back to `/docs` and try each one again.

## 📎 Expected result:

| Request | Before | After |
| ------- | ------ | ----- |
| Mark Toby as adopted with `GET` | `200` | `405` |
| Mark Toby as adopted with `POST` | `405` | `200` |
| A new visit | `200` | `201` |
| Change a visit to -3 people | `200` | `422` |
| The list of visits | With phone numbers | Without them |

## 💡 Hints:

+ A `GET` can be repeated or done in advance, by a browser or a search engine. That's why it never changes anything.

+ In message 3, two models receive a number of people. Do the two check it?

+ In message 4, the model for the answer already exists. Who uses it?
