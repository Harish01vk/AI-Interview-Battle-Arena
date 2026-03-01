import streamlit as st
from streamlit_ace import st_ace
from chains import question_chain, evaluation_chain, approach_chain, test_chain, optimization_chain, debug_chain
from prompts import get_approach_prompt

st.set_page_config(
    page_title="AI Technical Interview Agent",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# CLEAN PROFESSIONAL DARK THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background: #0f172a !important;
    color: #f1f5f9 !important;
}

#MainMenu, footer, header { visibility: hidden; }
[data-testid="stSidebar"] { display: none; }

.block-container {
    max-width: 1300px !important;
    padding: 2rem 3rem !important;
}

/* Card */
.card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 8px 24px rgba(0,0,0,0.4);
}

/* Header */
.header {
    margin-bottom: 2rem;
}

.header-title {
    font-size: 1.4rem;
    font-weight: 800;
    letter-spacing: -0.02em;
}

.header-sub {
    font-size: 0.85rem;
    color: #94a3b8;
}

/* Selectbox */
.stSelectbox > div > div {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    color: #f1f5f9 !important;
}

/* Buttons */
.stButton > button {
    border-radius: 12px !important;
    font-weight: 600 !important;
    border: none !important;
    background: linear-gradient(135deg,#3b82f6,#8b5cf6) !important;
    color: white !important;
    box-shadow: 0 6px 18px rgba(59,130,246,0.4) !important;
    transition: all 0.2s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px);
}

/* Section title */
.section-title {
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    margin-bottom: 1rem;
    color: #cbd5e1;
}

/* Divider */
.divider {
    margin: 2.5rem 0;
    border-top: 1px solid #334155;
}

/* Metric */
.metric-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 14px;
    padding: 1.2rem;
    text-align: center;
}

.metric-value {
    font-size: 2rem;
    font-weight: 800;
    margin-top: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="header">
    <div class="header-title">AI Technical Interview Agent</div>
    <div class="header-sub">Enterprise-grade coding interview simulation</div>
</div>
""", unsafe_allow_html=True)

# =========================================================
# FILTER BAR
# =========================================================
if "phase" not in st.session_state:
    st.session_state["phase"] = "question"

f1, f2, f3, f4 = st.columns([1,1,1,0.6])

with f1:
    topic = st.selectbox("Topic", ["Arrays", "Linked List", "Trees", "Graphs"], label_visibility="collapsed")

with f2:
    difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], label_visibility="collapsed")

with f3:
    language = st.selectbox("Language", ["Python", "Java", "C++", "JavaScript"], label_visibility="collapsed")

with f4:
    if st.button("Reset"):
        st.session_state.clear()
        st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

# =========================================================
# MAIN LAYOUT
# =========================================================

col1, col2 = st.columns([1, 1.2], gap="large")

# -------------------------
# LEFT — Problem
# -------------------------

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Problem Statement</div>', unsafe_allow_html=True)

    if st.button("Generate Question", use_container_width=True):
        with st.spinner("Generating problem..."):
            question = question_chain.invoke({
                "topic": topic,
                "difficulty": difficulty
            })
            st.session_state["question"] = question
            st.session_state["phase"] = "approach"

    st.markdown("<br>", unsafe_allow_html=True)

    if "question" in st.session_state:
        st.markdown(st.session_state["question"])
    else:
        st.info("Click Generate Question to begin.")

    st.markdown('</div>', unsafe_allow_html=True)
    

    if "question" in st.session_state and "approach_asked" not in st.session_state:
        with st.spinner("Interviewer asking for approach..."):
            followup = approach_chain.invoke({
                "question": st.session_state["question"]
            })
            st.session_state["approach_prompt"] = followup
            st.session_state["approach_asked"] = True

    if "approach_prompt" in st.session_state:
        st.markdown("### Interviewer")
        st.write(st.session_state["approach_prompt"])

        approach = st.text_area("Explain your approach")

        if st.button("Submit Approach"):
            st.session_state["approach"] = approach
            st.session_state["approach_done"] = True

# -------------------------
# RIGHT — Code Editor
# -------------------------

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Code Editor</div>', unsafe_allow_html=True)

    answer = st_ace(
        language=language.lower(),
        theme="monokai",
        height=450,
        font_size=14,
        key="dsa_editor",
        wrap=True,
        auto_update=True,
    )

    st.markdown('</div>', unsafe_allow_html=True)

# =========================================================
# SUBMIT
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)
submit = st.button("Submit Code", use_container_width=True)

if submit:
    if "question" not in st.session_state:
        st.warning("Generate a question first.")
    elif not answer or not answer.strip():
        st.warning("Write your solution before submitting.")
    else:
        with st.spinner("Running test cases..."):
            test_result = test_chain.invoke({
                "question": st.session_state["question"],
                "answer": answer,
                "language": language
            })

        st.session_state["tests"] = test_result
        st.session_state["phase"] = "testing"


if st.session_state.get("phase") == "testing":
    tests = st.session_state["tests"]

    st.markdown("### 🧪 Test Results")

    all_passed = True

    for idx, t in enumerate(tests["tests"]):
        st.markdown(f"**Test Case {idx+1}**")
        st.write("Input:", t["input"])
        st.write("Expected:", t["expected_output"])
        st.write("Predicted:", t["predicted_output"])

        if t["result"] == "Pass":
            st.success("Pass")
        else:
            st.error("Fail")
            all_passed = False

        st.markdown("---")

    # Decide next phase
    if all_passed:
        st.session_state["phase"] = "optimization"
    else:
        st.session_state["phase"] = "debug"

if st.session_state.get("phase") == "debug":
    st.markdown("### 🧠 Debug Discussion")

    failed_tests = [
        t for t in st.session_state["tests"]["tests"]
        if t["result"] == "Fail"
    ]

    with st.spinner("Interviewer asking debugging questions..."):
        debug_response = debug_chain.invoke({
            "failed_tests": failed_tests
        })

    st.write(debug_response)

if st.session_state.get("phase") == "optimization":
    st.markdown("### 🚀 Optimization Discussion")

    with st.spinner("Interviewer asking optimization questions..."):
        opt_response = optimization_chain.invoke({
            "question": st.session_state["question"]
        })

    st.write(opt_response)

    if st.button("Proceed to Final Evaluation"):
        st.session_state["phase"] = "final"

if st.session_state.get("phase") == "final":
    with st.spinner("Generating Final Evaluation..."):
        result = evaluation_chain.invoke({
            "question": st.session_state["question"],
            "answer": answer,
            "language": language
        })

    st.session_state["eval"] = result

# =========================================================
# EVALUATION
# =========================================================

if "eval" in st.session_state:
    res = st.session_state["eval"]

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown("### Evaluation Report")

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.markdown(f'<div class="metric-card">Overall Score<div class="metric-value">{res.overall_score}</div></div>', unsafe_allow_html=True)

    with m2:
        st.markdown(f'<div class="metric-card">Technical Depth<div class="metric-value">{res.technical_depth}</div></div>', unsafe_allow_html=True)

    with m3:
        st.markdown(f'<div class="metric-card">Problem Solving<div class="metric-value">{res.problem_solving}</div></div>', unsafe_allow_html=True)

    with m4:
        st.markdown(f'<div class="metric-card">Clarity<div class="metric-value">{res.communication_clarity}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>")

    s1, s2 = st.columns(2)

    with s1:
        st.subheader("Strengths")
        for s in res.strengths:
            st.success(s)

    with s2:
        st.subheader("Areas to Improve")
        for w in res.weaknesses:
            st.warning(w)

    st.markdown("<br>")
    st.subheader("Improvement Plan")
    st.info(res.improvement_plan)