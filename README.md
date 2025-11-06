# MacroMate - Smart Food Buddy

MacroMate is a minimal starter that helps plan diets and suggest recipes.

## Quick start (local)

### Run with Python (recommended for developers)
1. From project root create & activate venv:
   ```bash
   python -m venv venv
   # mac/linux
   source venv/bin/activate
   # windows (powershell)
   # venv\Scripts\Activate.ps1
   ```
2. Install dependencies and run:
   ```bash
   pip install -r backend/requirements.txt
   flask run
   ```
3. Open http://localhost:5000

### Run with Docker (recommended for others)
```bash
docker build -t macromate .
docker run -p 5000:5000 macromate
# then open http://localhost:5000
```

### Run with docker-compose
```bash
docker-compose up --build
```

## API endpoints
- `POST /api/recipes`  — JSON `{ "ingredients": ["chicken","rice"] }`
- `POST /api/plan`     — JSON `{ "calories": 2000 }`

## Deploying
- Use Docker image on Render / Railway / Heroku (container) or deploy via GitHub Actions.

## Notes
- This is a small starter. Extend recipes.json, add auth, user storage, or connect to third-party recipe APIs.
