
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="OIL TO GREEN | 여수산단 탐험",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------
# 디자인
# -----------------------------
st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"], p, label, li, span {
    font-family: 'Noto Sans KR', sans-serif !important;
    color: #17251F !important;
}

.stApp {
    background: #F4F7F2;
    color: #17251F !important;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

/* 메인 화면 */
.hero {
    background: linear-gradient(130deg, #092D25, #116044);
    padding: 55px 35px;
    border-radius: 24px;
    color: #FFFFFF !important;
    text-align: center;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: clamp(38px, 7vw, 70px);
    font-weight: 900;
    letter-spacing: -3px;
}

.hero h2 {
    color: #FFFFFF !important;
    font-weight: 800;
}

.hero p {
    color: #FFFFFF !important;
    font-size: 18px;
    font-weight: 600;
}

/* 제목 */
h1, h2, h3, h4 {
    color: #102D26 !important;
    font-weight: 900 !important;
}

/* 본문 */
.stMarkdown p, .stMarkdown li {
    color: #17251F !important;
    font-weight: 500;
    line-height: 1.8;
}

/* 카드 */
.section {
    padding: 24px;
    background: #FFFFFF;
    border-radius: 18px;
    margin: 14px 0;
    border: 1px solid #D5E0D8;
    color: #17251F !important;
}

.tag {
    color: #FFFFFF !important;
    font-weight: 900;
    letter-spacing: 2px;
}

.small {
    color: #35483E !important;
    font-size: 14px;
    font-weight: 600;
}

/* 입력창 */
.stSelectbox label,
.stRadio label,
.stMultiSelect label {
    color: #102D26 !important;
    font-weight: 800 !important;
}

.stSelectbox div,
.stRadio div {
    color: #17251F !important;
}

/* 버튼 */
.stButton button {
    background: #126344;
    color: #FFFFFF !important;
    border: none;
    border-radius: 12px;
    min-height: 45px;
    font-weight: 800;
}

.stButton button p {
    color: #FFFFFF !important;
}

.stButton button:hover {
    background: #0A402E;
    border: 2px solid #0A402E;
}

/* 안내문 */
.stAlert p {
    color: #17251F !important;
    font-weight: 600;
}

/* 점수 */
[data-testid="stMetricValue"] {
    color: #075B3B !important;
    font-weight: 900 !important;
}

[data-testid="stMetricLabel"] {
    color: #263D32 !important;
    font-weight: 700 !important;
}

/* 펼침 메뉴 */
[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #D5E0D8;
    border-radius: 12px;
}

[data-testid="stExpander"] summary {
    color: #102D26 !important;
    font-weight: 800;
}

/* 진행률 */
.stProgress > div > div > div {
    background: #138052;
}

/* 하단 글씨 */
.stCaption {
    color: #46574D !important;
    font-weight: 500;
}
</style>

""", unsafe_allow_html=True)

# -----------------------------
# 상태 관리
# -----------------------------
if "score" not in st.session_state:
    st.session_state.score = 0
if "completed" not in st.session_state:
    st.session_state.completed = []
if "ball_done" not in st.session_state:
    st.session_state.ball_done = False

def reward(name, points):
    if name not in st.session_state.completed:
        st.session_state.completed.append(name)
        st.session_state.score += points

# -----------------------------
# 메인 화면
# -----------------------------
st.markdown("""
<div class="hero">
    <div class="tag">YEOSU INDUSTRIAL COMPLEX PROJECT</div>
    <h1>OIL TO GREEN</h1>
    <h2>검은 석유에서 푸른 미래까지</h2>
    <p>
    석유의 여정을 추적하고, 화학의 원리를 발견하고,<br>
    나만의 배구공과 미래 친환경 산업단지를 만들어 보세요.
    </p>
    🌊 원유의 이동　🧪 화학의 발견　🏐 배구공 제작　🌱 미래 설계
</div>
""", unsafe_allow_html=True)

st.write("")

c1, c2, c3 = st.columns(3)
c1.metric("나의 탐험 점수", f"{st.session_state.score} P")
c2.metric("완료한 미션", f"{len(st.session_state.completed)} / 5")
c3.metric("탐험 진행률", f"{len(st.session_state.completed)*20}%")

st.progress(len(st.session_state.completed) / 5)

st.divider()

# -----------------------------
# SECTION 1
# -----------------------------
st.markdown("## 01. 석유의 여정")
st.caption("OIL JOURNEY | 원유는 어떻게 여수까지 올까?")

st.info(
    "여수산단의 석유화학 산업은 해외에서 들어오는 원유와 "
    "다양한 석유화학 원료를 바탕으로 운영됩니다."
)

st.markdown("""
<div class="section">
<h3>🚢 원유가 이동하는 6단계</h3>
</div>
""", unsafe_allow_html=True)

steps = [
    ("🌍", "산유국", "중동 등 산유국에서 원유를 생산한다."),
    ("🚢", "유조선", "대형 유조선으로 원유를 해상 운송한다."),
    ("⚓", "원유 부두", "여수의 원유 부두에서 원유를 하역한다."),
    ("🛢️", "저장탱크", "송유관을 통해 원유를 저장탱크로 이동시킨다."),
    ("🏭", "정유공장", "원유를 정제하여 여러 석유제품과 원료를 얻는다."),
    ("🧪", "석유화학공장", "납사 등을 활용하여 기초 화학 원료를 생산한다.")
]

for icon, title, desc in steps:
    with st.container(border=True):
        a, b = st.columns([1, 5])
        a.markdown(f"# {icon}")
        b.markdown(f"**{title}**")
        b.write(desc)

st.markdown("### 직접 확인하는 질문")

q1 = st.radio(
    "유조선이 운반한 원유는 어디에 먼저 저장될까?",
    ["화학제품 포장창고", "원유 저장탱크", "배구공 공장"],
    key="q1"
)

if st.button("정답 확인", key="q1btn"):
    if q1 == "원유 저장탱크":
        st.success("정답! 원유는 저장탱크에 보관된 후 정제시설로 이동해.")
        reward("oil", 10)
    else:
        st.error("다시 생각해 봐! 원유를 정제하기 전에 저장하는 시설이 있어.")

# -----------------------------
# SECTION 2
# -----------------------------
st.divider()
st.markdown("## 02. 여수국가산업단지")
st.caption("PETROCHEMICAL INDUSTRY")

st.write("""
여수국가산업단지는 전라남도 여수에 위치한 대규모 산업단지야.
정유, 석유화학, 비료 등의 산업이 모여 있으며,
원료와 에너지, 생산시설이 서로 연결되어 있어.
""")

st.markdown("""
<div class="section">
<h3>🧪 석유는 어떻게 다양한 물질이 될까?</h3>
<p>원유를 정제하면 여러 석유제품을 얻을 수 있고,
납사를 열분해하는 석유화학 공정을 거치면
에틸렌, 프로필렌, 부타디엔 등의 기초 원료를 생산할 수 있어.</p>
</div>
""", unsafe_allow_html=True)

products = {
    "에틸렌": "폴리에틸렌(PE) 등의 플라스틱 원료",
    "프로필렌": "폴리프로필렌(PP) 등의 플라스틱 원료",
    "부타디엔": "합성고무 제조에 쓰이는 주요 원료",
    "벤젠": "나일론 등의 화학제품을 만드는 여러 공정의 출발 원료"
}

for name, desc in products.items():
    with st.expander(f"🔬 {name} 알아보기"):
        st.write(desc)

st.success(
    "핵심: 석유는 단순한 연료가 아니라 "
    "우리 생활에 필요한 다양한 화학제품의 원료이기도 해."
)

if st.button("산업단지 탐험 완료 +10점"):
    reward("industry", 10)
    st.success("미션 완료!")

# -----------------------------
# SECTION 3
# -----------------------------
st.divider()
st.markdown("## 03. 배구공의 비밀")
st.caption("FROM PETROCHEMICALS TO VOLLEYBALL")

st.write("""
배구공은 단순한 고무공이 아니야.
제품에 따라 외부 표면, 내부 공기주머니, 보강층 등
여러 재료가 결합된 복합적인 제품이야.
""")

materials = [
    ("🟠", "부틸고무", "내부 공기주머니", "공기가 쉽게 빠져나가지 않도록 도와줘."),
    ("🧵", "나일론", "보강층", "공의 형태를 유지하고 내구성을 높여줘."),
    ("⚪", "폴리우레탄(PU)", "외부 표면", "부드러운 촉감과 표면 내구성을 제공해."),
    ("🧴", "접착제", "결합층", "제품의 여러 층을 붙이는 역할을 해.")
]

for icon, name, part, desc in materials:
    with st.container(border=True):
        st.markdown(f"### {icon} {name}")
        st.caption(part)
        st.write(desc)

st.info(
    "참고: 실제 제품은 제조사와 모델에 따라 재료와 제조방식이 다를 수 있어."
)

if st.button("재료 탐험 완료 +10점"):
    reward("materials", 10)
    st.success("미션 완료!")

# -----------------------------
# SECTION 4 : 게임
# -----------------------------
st.divider()
st.markdown("# 🏐 04. 슈의 배구공 공장")
st.caption("SHU'S VOLLEYBALL FACTORY")

st.markdown("""
<div class="section">
<h3>🎮 나만의 배구공을 만들어 보자!</h3>
<p>
공장에 도착했어! 하지만 재료가 뒤섞여 있어.<br>
각 부품에 맞는 재료를 선택해서 완벽한 배구공을 만들어 줘!
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 1단계. 내부 공기주머니 만들기")

bladder = st.selectbox(
    "공기를 담아둘 내부 재료",
    ["재료 선택", "부틸고무", "나일론", "폴리우레탄"],
    key="bladder"
)

st.markdown("### 2단계. 공의 형태 보강하기")

winding = st.selectbox(
    "공의 형태를 지탱하는 재료",
    ["재료 선택", "나일론", "부틸고무", "폴리우레탄"],
    key="winding"
)

st.markdown("### 3단계. 외부 표면 만들기")

cover = st.selectbox(
    "손으로 직접 만지는 외부 표면",
    ["재료 선택", "폴리우레탄(PU)", "부틸고무", "에틸렌"],
    key="cover"
)

st.markdown("### 4단계. 재료 결합하기")

glue = st.selectbox(
    "재료들을 결합하는 역할",
    ["재료 선택", "접착제", "물", "모래"],
    key="glue"
)

if st.button("🏐 배구공 완성하기!", type="primary", use_container_width=True):

    answers = [
        bladder == "부틸고무",
        winding == "나일론",
        cover == "폴리우레탄(PU)",
        glue == "접착제"
    ]

    score = sum(answers)

    st.markdown(f"## 제작 결과: {score}/4")

    if score == 4:
        st.balloons()
        st.success("🎉 완벽한 배구공 완성!")
        st.markdown("""
        ### 🏐 축하해!
        - 부틸고무: 공기 유지
        - 나일론: 형태 보강
        - PU: 부드러운 외부 표면
        - 접착제: 층을 결합

        석유화학 소재가 스포츠 용품으로 활용되는 과정을 이해했어!
        """)
        reward("game", 30)
        st.session_state.ball_done = True

    else:
        st.warning(f"{4-score}개의 재료를 다시 확인해 보자!")

        explanations = [
            "내부 공기주머니에는 공기 유지에 유리한 부틸고무가 대표적으로 사용돼.",
            "나일론은 공의 구조를 보강하는 데 활용돼.",
            "PU는 배구공의 외부 합성피혁 재료로 사용될 수 있어.",
            "접착제는 여러 재료층을 결합하는 데 사용돼."
        ]

        for ok, explanation in zip(answers, explanations):
            st.write(("✅ " if ok else "❌ ") + explanation)

if st.session_state.ball_done:
    st.success("배구공 공장 미션을 완료했어!")

# -----------------------------
# SECTION 5
# -----------------------------
st.divider()
st.markdown("# 🌱 05. 미래의 여수산단 만들기")
st.caption("DESIGN YOUR GREEN INDUSTRIAL COMPLEX")

st.write("""
이제 미래의 여수국가산업단지를 직접 설계해 보자.
어떤 기술을 도입해야 탄소 배출을 줄이고
자원을 효율적으로 활용할 수 있을까?
""")

green_options = {
    "☀️ 신재생에너지": 20,
    "💨 탄소 포집·활용·저장(CCUS)": 20,
    "♻️ 산업부산물 재활용": 25,
    "🧬 바이오화학 소재": 20,
    "💧 친환경 수소": 15,
    "🤖 AI 에너지 관리": 15
}

selected = st.multiselect(
    "미래 산업단지에 도입하고 싶은 기술을 선택해 줘!",
    list(green_options.keys())
)

if st.button("🌳 나의 미래 여수산단 설계하기", type="primary"):
    total = sum(green_options[x] for x in selected)
    st.markdown("## 나의 미래 산단")

    for item in selected:
        st.write("✅ " + item)

    st.metric("미래 친환경 설계 점수", f"{total}점")
    st.progress(min(total / 100, 1.0))

    if total >= 75:
        st.success("🌍 훌륭한 친환경 산업단지 설계야!")
    elif total >= 40:
        st.info("좋은 출발이야! 더 다양한 친환경 기술을 도입해 보자.")
    else:
        st.warning("다른 기술도 선택해서 산단의 변화를 만들어 보자.")

    reward("green", 20)

# -----------------------------
# 최종 퀴즈
# -----------------------------
st.divider()
st.markdown("## 🧠 최종 탐험 퀴즈")

quiz = [
    ("원유를 운반하는 대표적인 선박은?", 
     ["유조선", "여객선", "어선"], 0),
    ("배구공 내부 공기주머니에 사용되는 대표적인 재료는?",
     ["나일론", "부틸고무", "유리"], 1),
    ("탄소를 포집하고 저장하는 기술은?",
     ["CCUS", "GPS", "LED"], 0)
]

for i, (question, options, answer) in enumerate(quiz):
    st.markdown(f"**Q{i+1}. {question}**")
    st.radio(
        "정답 선택",
        options,
        key=f"final_{i}",
        label_visibility="collapsed"
    )

if st.button("최종 퀴즈 채점하기"):
    correct = 0
    for i, (_, options, answer) in enumerate(quiz):
        if st.session_state[f"final_{i}"] == options[answer]:
            correct += 1

    st.metric("퀴즈 점수", f"{correct}/3")
    if correct == 3:
        st.balloons()
        st.success("완벽해! 석유에서 미래 산업까지 모두 이해했어.")
        reward("quiz", 20)
    else:
        st.info("틀린 문제를 다시 읽어 보고 도전해 봐!")

# -----------------------------
# 마무리
# -----------------------------
st.divider()

st.markdown("""
<div class="hero">
    <h1>OIL TO GREEN 🌱</h1>
    <h2>우리가 만드는 여수의 미래</h2>
    <p>
    석유를 이해하는 것에서 시작해<br>
    지속 가능한 미래 산업을 만드는 것까지.
    </p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("### 📚 참고 자료 및 더 알아보기")

st.markdown("""
- [GS칼텍스 생산 공정](https://www.gscaltex.com/en/business/productionbase)
- [여수국가산업단지 소개 - 여수시](https://www.yeosu.go.kr/yseng/industry/invest/yeosu)
- [여천NCC 생산시설 및 제품](https://www.yncc.co.kr/en/product/factory.do)
- [FIVB 배구 규정](https://www.fivb.com/)
""")

st.caption(
    "본 사이트는 교육 목적으로 제작된 산업·화학 학습 콘텐츠입니다. "
    "실제 공정과 제품의 재료 구성은 기업과 제품에 따라 달라질 수 있습니다."
)

st.markdown(
    f"### 🏆 최종 탐험 점수: {st.session_state.score} P"
)
