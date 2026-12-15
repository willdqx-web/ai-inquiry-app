import streamlit as st
import pandas as pd
import time

# サイドバー
page = st.sidebar.radio(
    "メニュー",
    ["問い合わせ入力", "問い合わせ一覧"]
)

# 問い合わせ入力画面
if page == "問い合わせ入力":

    st.title("総務問い合わせ入力")
    st.write("社員から総務への問い合わせを入力してください。")

    with st.form("inquiry_form"):

        name = st.text_input("氏名")

        question = st.text_area(
            "問い合わせ内容", height=160
        )

        category = st.selectbox(
            "カテゴリ",
            ["休暇", "給与", "福利厚生", "その他"]
        )

        priority = st.radio(
            "緊急度", ["高", "中", "低"]
        )

        agree = st.checkbox("内容を確認しました")

        submitted = st.form_submit_button("確認する")

    if submitted:
        if question.strip() == "":
            st.error("問い合わせ内容を入力してください。")
        else:
            with st.spinner("処理中..."):
                time.sleep(2)

            st.success("入力内容を受け付けました。")
            st.subheader("入力された内容")
            st.write("氏名：", name)
            st.write("問い合わせ内容：", question)
            st.write("カテゴリ：", category)
            st.write("緊急度：", priority)
            st.write("確認済み：", agree)

# 問い合わせ一覧画面
elif page == "問い合わせ一覧":

    st.title("問い合わせ一覧")

    # サンプルデータ
    data = [
        {
            "氏名": "山田",
            "問い合わせ内容": "有給休暇について",
            "カテゴリ": "休暇"
        },
        {
            "氏名": "田中",
            "問い合わせ内容": "給与明細について",
            "カテゴリ": "給与"
        }
    ]

    df = pd.DataFrame(data)

    st.dataframe(df, hide_index=True)

    