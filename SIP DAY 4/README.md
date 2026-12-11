# SIP Day 4: Quest API

A small FastAPI app that stores quests in memory. A quest has between 1 and 2
hearts; its ID is generated when it is created. Data is cleared when the server
stops.

## Run it

```bash
cd "SIP DAY 4"
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to try the
endpoints interactively with Swagger UI.

## Endpoints

- `POST /quest` — create a quest. Send `{"hearts": 1}` or `{"hearts": 2}`.
  Returns `201` with the generated `quest_id`, hearts, and `success: true`.
- `GET /quest/{quest_id}` — retrieve a created quest. An unknown ID returns
  `404`.

You can also test with curl:

```bash
curl -i -X POST http://127.0.0.1:8000/quest \
  -H "Content-Type: application/json" \
  -d '{"hearts": 2}'
```

Copy the `quest_id` from the response and use it in:

```bash
curl -i http://127.0.0.1:8000/quest/<quest_id>
```
