import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

class InquiryResult(BaseModel):
    category: str
    priority: str
    answer: str

def analyze_with_gemini(question: str) -> str:
    prompt = f"""
あなたは総務部門の問い合わせ一次回答担当です。
社員からの問い合わせを読み、以下の3点を日本語で返してください。

1. カテゴリ
2. 緊急度（高・中・低）
3. 回答案

問い合わせ:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text

def analyze_with_gemini_structured(question: str) -> InquiryResult:
    prompt = f"""
あなたは総務部門の問い合わせ一次回答担当です。
社員からの問い合わせを読み、カテゴリ・緊急度・回答案を判定してください。

- category: 問い合わせのカテゴリ（例: 休暇、備品、給与、保険、その他）
- priority: 緊急度を「高」「中」「低」のいずれかで返す
- answer: 社員への一次回答案（日本語、2～3文程度）

注意事項：
- 実在するか確認できない社内ルールを断定しないでください。
- 不明な手続きについては、総務担当者への確認を案内してください。
- 問い合わせ内容と関係のない回答はしないでください。
- 存在が確認できない申請書や書類を案内しないでください。

問い合わせ:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=InquiryResult,
        ),
    )

    parsed = response.parsed

    # SDKのバージョンによってリスト/タプルで返ることがある。
    # isinstanceではなく属性の有無で判定する。
    if not hasattr(parsed, 'category'):
        parsed = parsed[0]

    return parsed

if __name__ == "__main__":
    result = analyze_with_gemini_structured(
        "健康保険証を紛失しました。再発行の手続きを教えてください。"
    )

    print(result.category)
    print(result.priority)
    print(result.answer)

    # 辞書形式に変換する
    print(result.model_dump())