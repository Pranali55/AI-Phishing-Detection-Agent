import re
from urllib.parse import urlparse

URL_RE=re.compile(r'''(?i)\b(?:https?://|www\.)[^\s<>"'()]+''')
SHORTENERS={"bit.ly","tinyurl.com","t.co","is.gd","cutt.ly","rb.gy"}
RISKY_TLDS=(".zip",".mov",".click",".top",".xyz",".work")

def extract_urls(text):
    found=[]
    for u in URL_RE.findall(text or ""):
        u=u.rstrip(".,;:!?]")
        if u not in found: found.append(u)
    return found

def analyze_url(url):
    parsed=urlparse(url if "://" in url else "http://"+url)
    host=(parsed.hostname or "").lower()
    reasons=[]
    if not host: reasons.append("Hostname could not be parsed")
    if parsed.scheme=="http": reasons.append("Uses unencrypted HTTP")
    if "@" in parsed.netloc: reasons.append("Contains user-info syntax that can disguise destination")
    if host.startswith("xn--") or ".xn--" in host: reasons.append("Contains a punycode hostname")
    if host in SHORTENERS: reasons.append("Uses a URL shortener that hides the final destination")
    if len(host)>45: reasons.append("Unusually long hostname")
    if host.count("-")>=3: reasons.append("Hostname contains many hyphens")
    if re.search(r"\d{1,3}(?:\.\d{1,3}){3}",host): reasons.append("Uses an IP address instead of a domain")
    if any(host.endswith(t) for t in RISKY_TLDS): reasons.append("Uses a TLD sometimes seen in abuse; not proof by itself")
    if len(parsed.path)>80: reasons.append("Unusually long URL path")
    return {"url":url,"risk":"high" if len(reasons)>=3 else "medium" if reasons else "low","reasons":reasons}
