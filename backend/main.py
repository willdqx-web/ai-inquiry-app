from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# リクエストデータの定義
class InquiryRequest(BaseModel):
    question: str


# GET：動作確認用
@app.get("/")
def root():
    return {"message": "API is running"}


# POST：問い合わせ処理
@app.post("/analyze")
def analyze_inquiry(request: InquiryRequest):
    return {
        "category": "その他",
        "priority": "低",
        "answer": f"問い合わせ内容を受け付けました: {request.question}"
    }

@app.get("/categories")
def get_categories():
    return ["休暇", "給与", "その他"]