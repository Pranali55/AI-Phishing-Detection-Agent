from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from app.config import APP_NAME, ROOT
from app.schemas import AnalyzeRequest
from app.database import init_db, save_scan, get_history
from app.services.analyzer import analyze_email
from app.services.email_parser import parse_eml
from app.services.ai_explainer import explain_with_langgraph

@asynccontextmanager
async def lifespan(app):
    init_db()
    yield

app=FastAPI(title=APP_NAME,version="1.0.0",lifespan=lifespan)
static=ROOT/"app/static"
app.mount("/static",StaticFiles(directory=static),name="static")

@app.get("/",response_class=HTMLResponse)
async def home():
    return (static/"index.html").read_text(encoding="utf-8")

@app.get("/health")
async def health():
    return {"status":"ok","service":APP_NAME}

async def finish(sender,subject,body,with_ai):
    result=analyze_email(sender,subject,body)
    if with_ai:
        result["ai_explanation"]=await explain_with_langgraph({
          "sender":sender,"subject":subject,"verdict":result["verdict"],
          "risk_score":result["risk_score"],"phishing_probability":result["phishing_probability"],
          "indicators":result["indicators"],"urls":result["urls"],
          "recommendations":result["recommendations"]})
    result["scan_id"]=save_scan(sender,subject,result)
    return result

@app.post("/api/analyze")
async def analyze(request:AnalyzeRequest):
    try: return await finish(request.sender,request.subject,request.body,request.explain_with_ai)
    except Exception as exc: raise HTTPException(status_code=500,detail=f"Analysis failed: {type(exc).__name__}")

@app.post("/api/analyze-eml")
async def analyze_eml(file:UploadFile=File(...),explain_with_ai:bool=False):
    if not file.filename or not file.filename.lower().endswith(".eml"):
        raise HTTPException(status_code=400,detail="Please upload an .eml file")
    raw=await file.read()
    if len(raw)>2_000_000: raise HTTPException(status_code=413,detail="File exceeds 2 MB")
    parsed=parse_eml(raw)
    if not parsed["body"]: raise HTTPException(status_code=400,detail="No readable email body found")
    return await finish(parsed["sender"],parsed["subject"],parsed["body"],explain_with_ai)

@app.get("/api/history")
async def history(limit:int=20):
    if limit<1 or limit>100: raise HTTPException(status_code=400,detail="limit must be between 1 and 100")
    return {"items":get_history(limit)}
