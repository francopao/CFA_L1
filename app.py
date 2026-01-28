import numpy_financial as npf
import streamlit as st
import numpy as np
import time
import random
st.set_page_config(page_title="CFA L2 Performance Trainer", layout="centered")
def qm_rates_tab():

    
    
    # -------------------------------------------------
    # HELPERS
    # -------------------------------------------------
    def start_timer(q):
        st.session_state[f"start_time_{q}"] = time.time()
    
    def time_left(q, limit=50):
        return max(0, limit - int(time.time() - st.session_state[f"start_time_{q}"]))
    
    def shuffle_answers(correct, scale=0.15):
        wrong1 = correct * (1 + random.uniform(-scale, scale))
        wrong2 = correct * (1 + random.uniform(-scale, scale))
        answers = [correct, wrong1, wrong2]
        random.shuffle(answers)
        return answers
    
    # -------------------------------------------------
    # SESSION STATE INIT
    # -------------------------------------------------
    if "qm_question" not in st.session_state:
        st.session_state.qm_question = 1
        st.session_state.qm_score = 0


    # -------------------------------------------------
    # RANDOM PORTFOLIO DATA (NEW EACH RUN)
    # -------------------------------------------------
    np.random.seed()
    
    prices_start = np.random.randint(90, 120, 4)
    returns = np.random.uniform(-0.1, 0.2, 4)
    income = np.random.uniform(1, 5, 4)
    
    prices_end = prices_start * (1 + returns)
    
    inflation = round(np.random.uniform(0.02, 0.05), 3)
    rf = round(np.random.uniform(0.03, 0.06), 3)
    risk_premium = round(np.random.uniform(0.05, 0.08), 3)
    rD = round(np.random.uniform(0.04, 0.06), 3)
    VB_VE = round(np.random.uniform(0.3, 0.7), 2)
    
    HPR = (prices_end - prices_start + income) / prices_start
    GM = np.prod(1 + HPR) ** (1/4) - 1
    AM = np.mean(HPR)
    
    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------
    st.title("📘 CFA Level II – Performance Measurement Trainer")
    st.caption("50 seconds per question • Numeric answers only • Randomized data")
    
    with st.expander("📊 Portfolio Information"):
        st.write("**Prices Start:**", prices_start)
        st.write("**Prices End:**", prices_end.round(2))
        st.write("**Income:**", income.round(2))
        st.write(f"Inflation: {inflation}")
        st.write(f"Risk-free rate: {rf}")
        st.write(f"Risk premium: {risk_premium}")
        st.write(f"Cost of debt: {rD}")
        st.write(f"VB / VE: {VB_VE}")
    
    # -------------------------------------------------
    # QUESTION 1 – HPR MULTIPERIOD
    # -------------------------------------------------
    if st.session_state.qm_question == 1:
        st.subheader("❓ Question 1: Multiperiod Holding Period Return")
    
        if "start_time_1" not in st.session_state:
            start_timer(1)
    
        timer = time_left(1)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        correct = np.prod(1 + HPR) - 1
        options = shuffle_answers(correct)
    
        choice = st.radio(
            "Calculate the total multiperiod HPR:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q1") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"R = \prod_{t=1}^{n}(1 + HPR_t) - 1")
            st.write("Substitution:")
            st.write(np.round(1 + HPR, 4))
            st.write(f"Result = **{correct:.4f}**")
    
            if abs(choice - correct) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 2
    
    # -------------------------------------------------
    # QUESTION 2 – GEOMETRIC MEAN
    # -------------------------------------------------
    if st.session_state.qm_question == 2:
        st.subheader("❓ Question 2: Geometric Mean Return")
    
        if "start_time_2" not in st.session_state:
            start_timer(2)
    
        timer = time_left(2)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        options = shuffle_answers(GM)
    
        choice = st.radio(
            "Calculate the geometric mean return:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q2") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"GM = \left(\prod (1+R_t)\right)^{1/n} - 1")
            st.write(f"GM = **{GM:.4f}**")
    
            if abs(choice - GM) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 3
    
    # -------------------------------------------------
    # QUESTION 3 – TWRR
    # -------------------------------------------------
    if st.session_state.qm_question == 3:
        st.subheader("❓ Question 3: Time Weighted Rate of Return")
    
        if "start_time_3" not in st.session_state:
            start_timer(3)
    
        timer = time_left(3)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        TWRR = GM
        options = shuffle_answers(TWRR)
    
        choice = st.radio(
            "Calculate the TWRR:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q3") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"TWRR = GM(HPR_1, HPR_2, \dots)")
            st.write(f"TWRR = **{TWRR:.4f}**")
    
            if abs(choice - TWRR) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 4
    
    # -------------------------------------------------
    # QUESTION 4 – REAL RETURN
    # -------------------------------------------------
    if st.session_state.qm_question == 4:
        st.subheader("❓ Question 4: Real Return")
    
        if "start_time_4" not in st.session_state:
            start_timer(4)
    
        timer = time_left(4)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        real_return = (1 + GM) / (1 + inflation) - 1
        options = shuffle_answers(real_return)
    
        choice = st.radio(
            "Calculate the real return:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q4") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"(1+R_{real})=\frac{1+R_{nominal}}{1+\pi}")
            st.write(f"Real Return = **{real_return:.4f}**")
    
            if abs(choice - real_return) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 5
    
    # -------------------------------------------------
    # QUESTION 5 – LEVERAGED RETURN
    # -------------------------------------------------
    if st.session_state.qm_question == 5:
        st.subheader("❓ Question 5: Leveraged Return")
    
        if "start_time_5" not in st.session_state:
            start_timer(5)
    
        timer = time_left(5)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        RP = rf + risk_premium
        RL = RP + VB_VE * (RP - rD)
        options = shuffle_answers(RL)
    
        choice = st.radio(
            "Calculate the leveraged equity return:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q5") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"R_L = R_P + \frac{VB}{VE}(R_P - r_D)")
            st.write(f"R_L = **{RL:.4f}**")
    
            if abs(choice - RL) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 6
    
    # -------------------------------------------------
    # CASH FLOWS FOR MWRR (IRR)
    # -------------------------------------------------
    initial_investment = -1000
    cash_flows = [initial_investment]
    
    for _ in range(3):
        cash_flows.append(np.random.randint(-200, 300))
    
    terminal_value = np.random.randint(900, 1300)
    cash_flows.append(terminal_value)
    
    MWRR = npf.irr(cash_flows)
    
    # -------------------------------------------------
    # QUESTION 6 – MWRR (IRR)
    # -------------------------------------------------
    if st.session_state.qm_question == 6:
        st.subheader("❓ Question 6: Money-Weighted Rate of Return (MWRR)")
    
        if "start_time_6" not in st.session_state:
            start_timer(6)
    
        timer = time_left(6)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        st.write("Cash flows:")
        for t, cf in enumerate(cash_flows):
            st.write(f"t={t}: {cf}")
    
        options = shuffle_answers(MWRR)
    
        choice = st.radio(
            "Calculate the MWRR (IRR):",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q6") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"\sum_{t=0}^{T} \frac{CF_t}{(1+IRR)^t} = 0")
            st.write(f"IRR = **{MWRR:.4f}**")
    
            if abs(choice - MWRR) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 7
    
    # -------------------------------------------------
    # QUESTION 7 – EXPECTED RETURN (ARITHMETIC)
    # -------------------------------------------------
    if st.session_state.qm_question == 7:
        st.subheader("❓ Question 7: Expected Arithmetic Return")
    
        if "start_time_7" not in st.session_state:
            start_timer(7)
    
        timer = time_left(7)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        expected_return = AM
        options = shuffle_answers(expected_return)
    
        choice = st.radio(
            "Calculate the expected return:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q7") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"E(R) = \frac{1}{n}\sum R_t")
            st.write(f"E(R) = **{expected_return:.4f}**")
    
            if abs(choice - expected_return) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 8
    
    # -------------------------------------------------
    # QUESTION 8 – VOLATILITY
    # -------------------------------------------------
    if st.session_state.qm_question == 8:
        st.subheader("❓ Question 8: Portfolio Volatility")
    
        if "start_time_8" not in st.session_state:
            start_timer(8)
    
        timer = time_left(8)
        st.warning(f"⏱ Time left: {timer} seconds")
    
        volatility = np.std(HPR, ddof=1)
        options = shuffle_answers(volatility)
    
        choice = st.radio(
            "Calculate the portfolio volatility:",
            [round(o, 4) for o in options]
        )
    
        if st.button("Submit Q8") or timer == 0:
            st.markdown("### ✅ Solution")
            st.latex(r"\sigma = \sqrt{\frac{1}{n-1}\sum (R_t - \bar R)^2}")
            st.write(f"σ = **{volatility:.4f}**")
    
            if abs(choice - volatility) < 1e-4:
                st.success("Correct")
                st.session_state.qm_score += 1
            else:
                st.error("Incorrect")
    
            st.session_state.qm_question = 9
    
    
    # -------------------------------------------------
    # FINAL
    # -------------------------------------------------
    
    
    if st.session_state.qm_question > 8:
        st.balloons()
        st.header("🏁 Finished")
        st.metric("Score", f"{st.session_state.qm_score} / 8")
    
        st.markdown("""
        🔥 ** CFA Level I Performance Training**
        - TWRR vs MWRR
        - IRR with real cash flows
        - Arithmetic vs Geometric traps
        - Volatility under pressure
        """)
    
st.title("CFA Level I Master Trainer")

tabs = st.tabs([
    "QM–Rates",
    "Equity",
    "Fixed Income",
])

with tabs[0]:
    qm_rates_tab()

with tabs[1]:
    st.info("Equity Valuation module coming soon")

with tabs[2]:
    st.info("Fixed Income module coming soon")
