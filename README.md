# Habit Garden Tracker

Track habits and check-ins; streaks grow a virtual garden (seed/sprout/bloom/tree). SQLite, no account needed.

## Honest scope
- Portfolio/demo project with sample/local data; not connected to any real external service.
- No API keys needed. Core logic uses Python stdlib + SQLite.
- FastAPI entrypoint in `app/main.py` (health + routes below); business logic is in `app/core.py` and fully tested.

## Run tests
```bash
pip install -r requirements-dev.txt
pytest -q
```

## Run API (optional)
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints
- `POST /habits`
- `POST /habits/{id}/checkin`
- `GET /habits/{id}/summary`

## License
MIT
