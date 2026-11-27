import re
from app.services.url_analyzer import extract_urls, analyze_url

RULES={
"Urgent or threatening language":r"\b(urgent|immediately|within 24 hours|suspended|terminated|act now|final warning)\b",
"Credential or sensitive-data request":r"\b(password|verify your account|login credentials|bank details|one[- ]time passcode|otp)\b",
"Payment pressure":r"\b(gift card|wire transfer|payment overdue|pay now|crypto wallet)\b",
"Unexpected attachment instruction":r"\b(open the attachment|enable macros|invoice attached|download the file)\b",
"Account-verification language":r"\b(unusual activity|account locked|security alert|confirm your identity|update your details)\b"
}
def analyze_rules(sender,subject,body):
    text=f"{sender}\n{subject}\n{body}"
    indicators=[name for name,pattern in RULES.items() if re.search(pattern,text,re.I)]
    urls=[analyze_url(u) for u in extract_urls(text)]
    for item in urls:
        if item["risk"]!="low":
            indicators.extend("URL indicator: "+r for r in item["reasons"])
    if sender and re.search(r"\b(no[- ]?reply|support|security|admin)\b",sender,re.I):
        indicators.append("Generic support/security sender label; verify the actual domain")
    return indicators,urls
