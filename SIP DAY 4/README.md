# SIP Day 4: Quest Experiment

A small FastAPI backend and Streamlit website for creating and looking up quests.
A quest has between 1 and 2 hearts; its ID is generated when it is created. Data
is cleared when the backend stops.

## Run the backend

```bash
cd "SIP DAY 4"
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8001
```

## Run the website

In another terminal, from the `SIP DAY 4` directory:

```bash
python -m streamlit run streamlit_app.py
```

Open the Streamlit URL it prints (usually
[http://localhost:8501](http://localhost:8501)). The sidebar lets you change the
backend URL. FastAPI's interactive endpoint docs are at
[http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs).

## Endpoints

- `POST /quest` — create a quest. Send `{"hearts": 1}` or `{"hearts": 2}`.
  Returns `201` with the generated `quest_id`, hearts, and `success: true`.
- `GET /quest/{quest_id}` — retrieve a created quest. An unknown ID returns
  `404`.

You can also test the backend directly with curl:

```bash
curl -i -X POST http://127.0.0.1:8001/quest \
  -H "Content-Type: application/json" \
  -d '{"hearts": 2}'
```

Copy the `quest_id` from the response and use it in:

```bash
curl -i http://127.0.0.1:8001/quest/<quest_id>
```
