import streamlit as st
import requests

st.title("総務問い合わせ入力")

question = st.text_area("問い合わせ内容", height=160)

# カテゴリ一覧を取得する
response = requests.get(
    "http://127.0.0.1:8001/categories",
    timeout=10
)

categories = response.json()
category = st.selectbox("カテゴリ", categories)

# 問い合わせを送信する
if st.button("APIに送信する"):
    if question.strip() == "":
        st.error("問い合わせ内容を入力してください。")
    else:
        try:
            with st.spinner("処理中..."):
                response = requests.post(
                    "http://127.0.0.1:8001/analyze",
                    json={"question": question},
                    timeout=30
                )

                response.raise_for_status()
                result = response.json()

            st.write("カテゴリ:", result["category"])
            st.write("緊急度:", result["priority"])
            st.write("回答案:", result["answer"])

        except requests.exceptions.ConnectionError:
            st.error("APIに接続できません。サーバーの起動状態を確認してください。")

        except requests.exceptions.Timeout:
            st.error("処理がタイムアウトしました。もう一度お試しください。")

        except requests.exceptions.HTTPError:
            st.error("APIの処理に失敗しました。管理者にお問い合わせください。")

        except requests.exceptions.RequestException:
            st.error("通信エラーが発生しました。")

# 問い合わせ一覧を取得して表示する
st.subheader("問い合わせ一覧")

resp = requests.get(
    "http://127.0.0.1:8001/inquiries",
    timeout=10
)

if resp.status_code == 200:
    inquiries = resp.json()

    if inquiries:
        for item in inquiries:
            st.write(
                f"[{item['id']}] {item['created_at']}"
                f" | {item['question'][:40]}"
            )
    else:
        st.write("まだ問い合わせはありません。")