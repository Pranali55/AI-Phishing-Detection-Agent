from app.services.url_analyzer import extract_urls, analyze_url
from app.services.rule_engine import analyze_rules

def test_extract_urls():
    assert extract_urls("go https://example.test/a and https://example.test/a.")==["https://example.test/a"]

def test_http_flag():
    assert "Uses unencrypted HTTP" in analyze_url("http://example.test")["reasons"]

def test_password_and_urgency():
    found,_=analyze_rules("it@example.test","Urgent verification","Verify your password immediately")
    assert "Urgent or threatening language" in found
    assert "Credential or sensitive-data request" in found
