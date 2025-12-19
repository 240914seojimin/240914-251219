import streamlit as st
import random
import time

# 1. 페이지 설정
st.set_page_config(page_title="나는야 곱셈구구 마스터", page_icon="🚗")

# --- CSS 애니메이션 정의 (마법의 코드 영역) ---
# 이 부분이 자동차를 움직이게 만드는 핵심입니다.
car_animation_html = """
<style>
/* 1. 애니메이션 동작 정의 (왼쪽에서 오른쪽으로 이동) */
@keyframes drive-across {
    0% { transform: translateX(-50px); opacity: 0; } /* 시작: 화면 왼쪽 밖, 투명 */
    10% { opacity: 1; } /* 나타남 */
    95% { opacity: 1; } /* 계속 보임 */
    100% { transform: translateX(120vw); opacity: 0; } /* 끝: 화면 오른쪽 밖으로 사라짐 */
}

/* 2. 자동차 스타일 정의 */
.racing-car {
    font-size: 80px; /* 자동차 크기 */
    display: block;
    animation: drive-across 2.5s linear forwards; /* 2.5초 동안 애니메이션 실행 */
    position: relative;
    z-index: 999; /* 다른 글자들보다 위에 보이게 */
}

/* 3. 도로 스타일 정의 */
.road {
     border-bottom: 4px dashed #555; /* 회색 점선 도로 */
     margin-top: 20px;
     margin-bottom: 20px;
     overflow: hidden; /* 화면 밖으로 나간 자동차 숨김 */
}
</style>

<div class="road">
    <div class="racing-car">🚗💨💨💨</div>
</div>
"""
# -------------------------------------------


st.title("🚗 나는야 곱셈구구 마스터!")
st.write("부릉부릉~ 자동차와 함께 신나게 곱셈을 배워봐요!")

# 2. 메뉴 선택
menu = st.sidebar.radio("어디로 갈까요?", ["자동차 주차장 (원리)", "구구단 레이싱 (퀴즈)"])

# --- [1] 자동차 주차장 모드 (원리) ---
if menu == "자동차 주차장 (원리)":
    st.header("🏁 자동차로 배우는 곱셈 원리")
    st.write("자동차들이 주차장에 몇 대씩 있는지 세어볼까요?")
    
    col1, col2 = st.columns(2)
    with col1:
        dan = st.number_input("한 줄에 몇 대씩 세울까요? (단)", 2, 9, value=2)
    with col2:
        num = st.number_input("몇 줄을 세울까요? (배)", 1, 9, value=3)
    
    st.divider()
    
    # 시각화: 자동차 이모지 사용
    st.subheader(f"💡 {dan}씩 {num}묶음은?")
    
    for i in range(num):
        # 자동차 이모지 배치
        st.write(f"{i+1}층 주차장: " + "🚗 " * dan)
    
    result = dan * num
    st.success(f"모두 합치면? **{dan} × {num} = {result}** 대의 자동차가 있어요!")

# --- [2] 구구단 레이싱 모드 (퀴즈) ---
elif menu == "구구단 레이싱 (퀴즈)":
    st.header("🏎️ 구구단 레이싱! 정답을 맞춰라")
    st.caption("정답을 맞히면 멋진 레이싱카가 지나갑니다!")
    
    # 문제 생성을 위한 세션 상태 관리
    if 'q1' not in st.session_state:
        st.session_state.q1 = random.randint(2, 9)
        st.session_state.q2 = random.randint(1, 9)
        st.session_state.solved = False # 정답 여부 확인용

    q1 = st.session_state.q1
    q2 = st.session_state.q2

    # 문제 표시 영역 컨테이너로 감싸기 (화면 흔들림 방지)
    question_container = st.container()

    with question_container:
        st.info(f"📢 문제 나갑니다! :  **{q1} × {q2} = ?**")
        user_ans = st.number_input("정답 입력란:", min_value=0, value=0, step=1, key="answer_input")

        if st.button("결승선 통과! (정답 확인)"):
            if user_ans == (q1 * q2):
                # [핵심] 정답일 때 애니메이션 HTML 코드 주입
                # unsafe_allow_html=True가 있어야 HTML/CSS가 작동합니다.
                st.markdown(car_animation_html, unsafe_allow_html=True)
                
                st.success(f"🎉 와우! 정답입니다! {q1} × {q2} = {q1*q2} 성공!")
                st.session_state.solved = True # 정답 상태로 변경

            else:
                st.error("앗, 타이어에 펑크가 났나 봐요! 다시 계산해볼까요? 🛠️")

    # 정답을 맞힌 상태라면 '다음 문제' 버튼 표시
    if st.session_state.solved:
        if st.button("➡️ 다음 경주장으로 이동! (새 문제)"):
            # 상태 초기화 및 재실행
            del st.session_state.q1
            st.session_state.solved = False
            st.rerun() # 화면 새로고침