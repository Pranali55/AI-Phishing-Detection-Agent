# AI Phishing Detection & Email Security Agent

Defensive email-security starter project using Python, FastAPI, scikit-learn, LangGraph and OpenRouter.

## Features
- Analyze pasted email content or uploaded `.eml` files.
- Extract URLs and assess static indicators without visiting them.
- Train a TF-IDF + Logistic Regression classifier on the included synthetic dataset.
- Combine ML probability with explainable security rules.
- Optional LangGraph/OpenRouter explanation.
- SQLite scan history, dashboard, API, tests and Docker support.

**Safety:** This application never opens submitted URLs. It does not download attachments or execute content. AI explanations are advisory; deterministic findings and human review take priority. Use only data you are authorized to analyze.

## Structure
```text
app/
  main.py config.py schemas.py database.py
  services/
    analyzer.py email_parser.py url_analyzer.py rule_engine.py ml_service.py ai_explainer.py
  static/ index.html app.js styles.css
data/ phishing_training.csv sample_suspicious.eml
models/ .gitkeep
scripts/ train_model.py
tests/ test_analyzer.py test_api.py
.env.example .gitignore Dockerfile docker-compose.yml requirements.txt
```

## Windows setup (PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python scripts/train_model.py
uvicorn app.main:app --reload
```
If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
Open http://127.0.0.1:8000 and API docs at http://127.0.0.1:8000/docs.

Add your OpenRouter key and model in `.env` to enable optional AI explanations:
```env
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```
Never commit `.env` or API keys.

## API
- `POST /api/analyze` JSON: `sender`, `subject`, `body`, optional `explain_with_ai`.
- `POST /api/analyze-eml` multipart `.eml` upload.
- `GET /api/history?limit=20`
- `GET /health`

PowerShell example:
```powershell
$body = @{sender="security@example.test"; subject="Urgent verify account"; body="Verify your password immediately at http://login-example.test"; explain_with_ai=$false} | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/analyze -Method Post -ContentType "application/json" -Body $body
```

## Tests
```powershell
pytest -q
```

## Docker
```powershell
docker compose up --build
```

## GitHub upload
Create an empty GitHub repo named `AI-Phishing-Detection-Agent`, then:
```powershell
git init
git add .
git commit -m "Initial AI phishing detection agent"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/AI-Phishing-Detection-Agent.git
git push -u origin main
```
Replace `YOUR_USERNAME` with your GitHub username.

## Dataset and model limitations
`data/phishing_training.csv` is a small synthetic educational dataset to demonstrate the pipeline, not a validated production corpus. Expect poor generalization. For serious evaluation, obtain a legally licensed dataset, document provenance, remove personal data, prevent train/test leakage, and report precision, recall, F1 and false-positive rate.

## Production hardening
Add authentication, authorization, rate limiting, audit logs, secret management, retention controls, tenant isolation, monitored deployment and human approval for response actions. Do not send confidential email to an external LLM without organizational approval. Static URL heuristics are not reputation checks.
