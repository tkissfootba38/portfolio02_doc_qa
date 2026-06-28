import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("📄 文書Q&Aアプリ")
st.caption("アップロードした文書に質問できます")

uploaded_file = st.file_uploader("文書ファイルをアップロードしてください", type=["txt", "md"])

if uploaded_file is not None:
    document_text = uploaded_file.read().decode("utf-8")

    st.subheader("文書内容")
    st.text_area("アップロードされた文書", document_text, height=250)

    question = st.text_input("質問を入力してください")

    if st.button("質問する"):
        if question == "":
            st.warning("質問を入力してください")
        else:
            try:
                prompt = f"""
以下の文書をもとに、質問に答えてください。
答えは日本語でわかりやすく書いてください。

文書:
{document_text}

質問:
{question}
"""

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )

                answer = response.choices[0].message.content

                st.subheader("回答")
                st.write(answer)

                st.subheader("参照文章の一部")
                st.write(document_text[:500])

            except Exception as e:
                st.error(f"エラーが発生しました: {e}")

else:
    st.info("まず文書ファイルをアップロードしてください")