from app.services.rule_engine import analyze_rules
from app.services.ml_service import MLService
_model=None

def analyze_email(sender,subject,body):
    global _model
    if _model is None: _model=MLService()
    probability=_model.predict_probability(f"From: {sender}\nSubject: {subject}\n{body}")
    indicators,urls=analyze_rules(sender,subject,body)
    score=min(100,min(55,len(indicators)*12)+round(probability*45))
    verdict="Likely phishing" if score>=70 else "Suspicious" if score>=40 else "Likely legitimate"
    recommendations=[
      "Do not click links or open attachments until independently verified.",
      "Verify the sender using a known, trusted communication channel.",
      "Never provide passwords, MFA codes, or payment details from an email link."
    ]
    if urls: recommendations.append("Review URLs in an approved security tool; this app does not visit URLs.")
    if not indicators and probability<.4: recommendations.append("No strong indicators detected; this is not a guarantee of safety.")
    return {"verdict":verdict,"risk_score":int(score),"phishing_probability":round(probability,4),
      "summary":f"{verdict} assessment based on {len(indicators)} rule indicators and ML probability {probability:.0%}.",
      "indicators":indicators,"recommendations":recommendations,"urls":urls}
