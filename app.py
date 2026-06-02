import streamlit as st
import google.generativeai as genai

# 페이지 설정
st.set_page_config(
    page_title="축구 AI 챗봇",
    page_icon="⚽",
    layout="centered"
)

st.title("⚽ 축구 AI 챗봇")
st.caption("Gemini 2.5 Flash Lite 기반")

# API 키 불러오기
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except Exception:
    st.error("API 키를 불러올 수 없습니다. Secrets를 확인하세요.")
    st.stop()

# 모델 생성
try:
    model = genai.GenerativeModel("gemini-2.5-flash-lite")
except Exception as e:
    st.error(f"모델 초기화 오류: {e}")
    st.stop()

# 채팅 기록 저장
if "messages" not in st.session_state:
    st.session_state.messages = []

# 기존 채팅 출력
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 입력창
prompt = st.chat_input("축구에 대해 무엇이든 물어보세요!")

if prompt:
    # 사용자 메시지 저장
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        # 이전 대화 기록 문자열 생성
        history = ""
        for msg in st.session_state.messages[:-1]:
            history += f"{msg['role']}: {msg['content']}\n"

        full_prompt = f"""
당신은 축구 전문 AI입니다.
선수, 전술, 경기 분석, 규칙, 역사 등에 대해 답변하세요.

대화 기록:
{history}

사용자:
{prompt}
"""

        response = model.generate_content(full_prompt)

        answer = response.text

    except Exception as e:
        answer = f"오류가 발생했습니다.\n\n{e}"

    # 답변 저장
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)

# 채팅 초기화 버튼
if st.button("채팅 기록 삭제"):
    st.session_state.messages = []
    st.rerun()
