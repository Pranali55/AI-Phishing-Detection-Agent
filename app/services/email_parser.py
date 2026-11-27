from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from html.parser import HTMLParser
import re

class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]
    def handle_data(self, data):
        if data.strip(): self.parts.append(data.strip())

def parse_eml(raw: bytes):
    msg = BytesParser(policy=policy.default).parsebytes(raw)
    sender = parseaddr(msg.get("From", ""))[1]
    subject = str(msg.get("Subject", ""))
    bodies=[]
    parts = msg.walk() if msg.is_multipart() else [msg]
    for part in parts:
        if part.get_content_maintype()=="multipart" or part.get_content_disposition()=="attachment": continue
        if part.get_content_type() not in ("text/plain","text/html"): continue
        try: value=part.get_content()
        except Exception: continue
        if part.get_content_type()=="text/html":
            parser=VisibleText(); parser.feed(value); value=" ".join(parser.parts)
        bodies.append(str(value))
    return {"sender":sender,"subject":subject,"body":re.sub(r"\s+"," "," ".join(bodies)).strip()}
