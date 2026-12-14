import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="역사·종교 콘텐츠 생성기", layout="centered")
st.title("역사·종교 블로그 & 쇼츠 대본 생성기")

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.warning("Render의 Environment 탭에 OPENAI_API_KEY를 먼저 등록해 주세요.")
    st.stop()

client = OpenAI(api_key=api_key)

topic = st.text_input("주제나 인물, 사건을 입력하세요", placeholder="예: 삼국시대 불교 전래와 왕권 강화")

if st.button("원고 생성하기", type="primary"):
    if not topic.strip():
        st.error("주제를 입력해 주세요.")
    else:
        with st.spinner("블로그 원고와 쇼츠 대본을 작성 중입니다..."):
            prompt = f"""
            주제: {topic}
            위 역사·종교 주제를 바탕으로 아래 두 가지를 작성해 주세요.
            1. 네이버 블로그용 정보성 포스팅 (소제목 포함, 1,000자 내외)
            2. Vrew 제작용 1분 쇼츠 대본 (짧은 호흡의 내레이션 문장 위주)
            """
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
            )
            st.markdown(response.choices[0].message.content)
