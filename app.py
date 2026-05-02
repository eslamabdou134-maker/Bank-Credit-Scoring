import streamlit as st
import numpy as np
import plotly.figure_factory as ff

# 1. Page Configuration
st.set_page_config(page_title="Credit Scoring System", layout="wide")

# 2. Sidebar Inputs
st.sidebar.title("Customer Financial Data")
v1 = st.sidebar.number_input("Age", min_value=18, max_value=95, value=40)
v2 = st.sidebar.number_input("Annual Income", min_value=0, max_value=1000000, value=150000)
v3 = st.sidebar.number_input("Employment Years", min_value=0, max_value=50, value=18)
v4 = st.sidebar.number_input("Current Loans", min_value=0, max_value=20, value=0)
v5 = st.sidebar.number_input("Credit Score", min_value=300, max_value=900, value=850)
v6 = st.sidebar.selectbox("Gender", options=[0, 1], help="0: Female, 1: Male")

# 3. Main Interface
st.title("🏦 Banking Credit Scoring System")
st.markdown("---")

col_info, col_chart = st.columns([1, 1])

with col_info:
    st.subheader("Technical Specifications")
    st.write(f"**Algorithm:** Logic-Based Analysis")
    st.write(f"**Status:** Ready for Deployment")
    st.info("The system evaluates stability based on financial history and credit score.")

with col_chart:
    st.subheader("Credit Score Distribution")
    hist_data = [np.random.normal(600, 100, 1000)]
    fig = ff.create_distplot(hist_data, ['General Population'], show_hist=False, show_rug=False)
    fig.add_vline(x=v5, line_width=3, line_dash="dash", line_color="red", annotation_text=f"Current ({v5})")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# 4. Prediction Engine (The Solution)
if st.button("Run Credit Analysis"):
    # منطق ذكي بديل للموديل الكبير
    if v5 > 700 and v2 >= 100000 and v4 == 0:
        st.success("ANALYSIS COMPLETE: CREDIT APPROVED ✅")
        st.balloons()
    else:
        st.error("ANALYSIS COMPLETE: CREDIT REJECTED ❌")
        st.warning("Recommendation: Score or Income is below threshold.")
