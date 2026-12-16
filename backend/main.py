from fastapi import FastAPI
from pydantic import BaseModel
from backend.storage import save_inquiry, load_inquiries
from backend.gemini_client import analyze_with_gemini_structured

app = FastAPI()


class InquiryRequest(BaseModel):
    question: str


# 動作確認用
@app.get("/")
def root():
    return {"message": "API is running"}


# 問い合わせ処理
@app.post("/analyze")
def analyze_inquiry(request: InquiryRequest):

    # Gemini APIによる分析
    result = analyze_with_gemini_structured(request.question)

    # AIの分析結果をJSONに保存
    item = save_inquiry(
        question=request.question,
        category=result.category,
        priority=result.priority,
        answer=result.answer
    )

    return item


# 問い合わせ一覧取得
@app.get("/inquiries")
def get_inquiries():
    return load_inquiries()
# カテゴリ一覧取得
@app.get("/categories")
def get_categories():
    return ["休暇", "備品", "給与", "保険", "その他"]