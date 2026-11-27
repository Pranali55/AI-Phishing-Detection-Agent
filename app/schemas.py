from pydantic import BaseModel, Field

class AnalyzeRequest(BaseModel):
    sender: str = Field(default="", max_length=500)
    subject: str = Field(default="", max_length=2000)
    body: str = Field(min_length=1, max_length=100000)
    explain_with_ai: bool = False
