import numpy_financial as npf
import streamlit as st
import numpy as np
import time
import random
st.set_page_config(page_title="CFA L2 Performance Trainer", layout="centered")
def qm_rates_tab():

    
    # -------------------------------------------------
    # FIXED RANDOM SEED FOR THE WHOLE QM EXERCISE
    # -------------------------------------------------
    if "qm_seed" not in st.session_state:
        st.session_state.qm_seed = np.random.randint(0, 1_000_000)

    np.random.seed(st.session_state.qm_seed)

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
    st.title("📘 CFA Level I")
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
    
st.title("CFA Level I")
#--------------------- cambio

def fixed_income_tab():

    import numpy as np
    import random
    import time

    # -------------------------------------------------
    # FIXED SEED
    # -------------------------------------------------
    if "fi_seed" not in st.session_state:
        st.session_state.fi_seed = np.random.randint(0, 1_000_000)

    np.random.seed(st.session_state.fi_seed)
    random.seed(st.session_state.fi_seed)

    # -------------------------------------------------
    # HELPERS
    # -------------------------------------------------
    def start_timer(q):
        st.session_state[f"fi_start_{q}"] = time.time()

    def time_left(q, limit=60):
        return max(0, limit - int(time.time() - st.session_state[f"fi_start_{q}"]))

    def shuffle_answers(correct, scale=0.15):
        noise = max(abs(correct) * scale, 0.01)
        answers = [
            correct,
            correct + random.uniform(-noise, noise),
            correct + random.uniform(-noise, noise),
        ]
        random.shuffle(answers)
        return answers

    # -------------------------------------------------
    # SESSION STATE
    # -------------------------------------------------
    if "fi_q" not in st.session_state:
        st.session_state.fi_q = 1
        st.session_state.fi_score = 0

    # -------------------------------------------------
    # BOND DATA
    # -------------------------------------------------
    FV = 1000
    coupon_rate = round(np.random.uniform(0.04, 0.07), 3)
    PMT = FV * coupon_rate
    N = np.random.randint(5, 10)

    flat_price = round(np.random.uniform(900, 1050), 2)
    accrued_interest = round(np.random.uniform(15, 45), 2)
    full_price = flat_price + accrued_interest

    rfr = round(np.random.uniform(0.025, 0.04), 3)
    credit_spread = round(np.random.uniform(0.015, 0.03), 3)
    YTM = rfr + credit_spread

    dy = 0.0025

    # -------------------------------------------------
    # PRICING FUNCTIONS
    # -------------------------------------------------
    def bond_price(y):
        pv = sum(PMT / (1 + y) ** t for t in range(1, N + 1))
        pv += FV / (1 + y) ** N
        return pv

    V0 = bond_price(YTM)
    V_minus = bond_price(YTM - dy)
    V_plus = bond_price(YTM + dy)

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------
    st.subheader("📗 Fixed Income – Integrated Bond Analysis (CFA Level II)")
    st.caption("60 seconds per question • One vignette • High-level reasoning")

    with st.expander("📊 Bond Information"):
        st.write(f"Face Value: {FV}")
        st.write(f"Coupon Rate: {coupon_rate}")
        st.write(f"Annual Coupon: {PMT:.2f}")
        st.write(f"Maturity: {N} years")
        st.write(f"Flat Price: {flat_price}")
        st.write(f"Accrued Interest: {accrued_interest}")
        st.write(f"Nominal RFR: {rfr}")
        st.write(f"Credit Spread: {credit_spread}")
        st.write(f"ΔYield: {dy}")

    # -------------------------------------------------
    # Q1 – EMBEDDED OPTION
    # -------------------------------------------------
    if st.session_state.fi_q == 1:
        st.subheader("❓ Question 1: Callable Bond – Investor Position")

        if "fi_start_1" not in st.session_state:
            start_timer(1)

        st.warning(f"⏱ Time left: {time_left(1)} seconds")

        options = ["B + C", "B − C", "B + P"]
        correct = "B − C"

        choice = st.radio("Callable bond payoff from investor’s perspective:", options)

        if st.button("Submit Q1", key="fi_submit_1"):
            st.latex(r"Callable\ Bond = B - C")

            if choice == correct:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 2

    # -------------------------------------------------
    # Q2 – FULL PRICE
    # -------------------------------------------------
    if st.session_state.fi_q == 2:
        st.subheader("❓ Question 2: Full Price")

        if "fi_start_2" not in st.session_state:
            start_timer(2)

        st.warning(f"⏱ Time left: {time_left(2)} seconds")

        correct = full_price
        options = shuffle_answers(correct)

        choice = st.radio(
            "Calculate the full (dirty) price:",
            [round(o, 2) for o in options]
        )

        if st.button("Submit Q2", key="fi_submit_2"):
            st.latex(r"Full\ Price = Flat\ Price + Accrued\ Interest")

            if abs(choice - correct) < 0.5:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 3

    # -------------------------------------------------
    # Q3 – CURRENT YIELD
    # -------------------------------------------------
    if st.session_state.fi_q == 3:
        st.subheader("❓ Question 3: Current Yield")

        if "fi_start_3" not in st.session_state:
            start_timer(3)

        st.warning(f"⏱ Time left: {time_left(3)} seconds")

        CY = PMT / full_price
        options = shuffle_answers(CY)

        choice = st.radio(
            "Calculate the current yield:",
            [round(o, 4) for o in options]
        )

        if st.button("Submit Q3", key="fi_submit_3"):
            st.latex(r"CY = \frac{Annual\ Coupon}{Full\ Price}")

            if abs(choice - CY) < 1e-4:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 4

    # -------------------------------------------------
    # Q4 – YTM (CORPORATE)
    # -------------------------------------------------
    if st.session_state.fi_q == 4:
        st.subheader("❓ Question 4: YTM of a Corporate Bond")

        if "fi_start_4" not in st.session_state:
            start_timer(4)

        st.warning(f"⏱ Time left: {time_left(4)} seconds")

        options = shuffle_answers(YTM)

        choice = st.radio(
            "Calculate the YTM:",
            [round(o, 4) for o in options]
        )

        if st.button("Submit Q4", key="fi_submit_4"):
            st.latex(r"YTM = RFR + Credit\ Spread")

            if abs(choice - YTM) < 1e-4:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 5

    # -------------------------------------------------
    # Q5 – PV OF BOND
    # -------------------------------------------------
    if st.session_state.fi_q == 5:
        st.subheader("❓ Question 5: Present Value of the Bond")

        if "fi_start_5" not in st.session_state:
            start_timer(5)

        st.warning(f"⏱ Time left: {time_left(5)} seconds")

        correct = V0
        options = shuffle_answers(correct)

        choice = st.radio(
            "Calculate the bond PV:",
            [round(o, 2) for o in options]
        )

        if st.button("Submit Q5", key="fi_submit_5"):
            st.latex(r"PV = \sum \frac{PMT}{(1+r)^t} + \frac{FV}{(1+r)^N}")

            if abs(choice - correct) < 2:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 6

    # -------------------------------------------------
    # Q6 – EFFECTIVE DURATION
    # -------------------------------------------------
    if st.session_state.fi_q == 6:
        st.subheader("❓ Question 6: Effective Duration")

        if "fi_start_6" not in st.session_state:
            start_timer(6)

        st.warning(f"⏱ Time left: {time_left(6)} seconds")

        EffDur = (V_minus - V_plus) / (2 * V0 * dy)
        options = shuffle_answers(EffDur)

        choice = st.radio(
            "Calculate effective duration:",
            [round(o, 3) for o in options]
        )

        if st.button("Submit Q6", key="fi_submit_6"):
            st.latex(r"EffDur = \frac{V_- - V_+}{2V_0\Delta y}")

            if abs(choice - EffDur) < 0.05:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 7

    # -------------------------------------------------
    # Q7 – CONVEXITY & %Δ PRICE
    # -------------------------------------------------
    if st.session_state.fi_q == 7:
        st.subheader("❓ Question 7: Convexity & %Δ Full Price")

        if "fi_start_7" not in st.session_state:
            start_timer(7)

        st.warning(f"⏱ Time left: {time_left(7)} seconds")

        Conv = (V_minus + V_plus - 2 * V0) / (V0 * dy ** 2)
        pct_change = -EffDur * dy + 0.5 * Conv * dy ** 2

        options = shuffle_answers(pct_change)

        choice = st.radio(
            "Estimate %Δ in full price:",
            [round(o, 4) for o in options]
        )

        if st.button("Submit Q7", key="fi_submit_7"):
            st.latex(r"\%\Delta P \approx -D\Delta y + \frac{1}{2}Conv(\Delta y)^2")

            if abs(choice - pct_change) < 0.001:
                st.success("Correct")
                st.session_state.fi_score += 1
            else:
                st.error("Incorrect")

            st.session_state.fi_q = 8

    # -------------------------------------------------
    # FINAL
    # -------------------------------------------------
    if st.session_state.fi_q > 7:
        st.balloons()
        st.header("🏁 Finished – Fixed Income")
        st.metric("Score", f"{st.session_state.fi_score} / 7")

        st.markdown("""
        🔥 **CFA Level II Fixed Income Mastery**
        - Embedded options intuition  
        - Full pricing mechanics  
        - Duration vs convexity  
        - Corporate yield decomposition  
        """)

#----------------- Equity investments

def equity_tab():

    import numpy as np
    import random
    import time
    import matplotlib.pyplot as plt

    # -------------------------------------------------
    # SEED
    # -------------------------------------------------
    if "eq_seed" not in st.session_state:
        st.session_state.eq_seed = np.random.randint(0, 1_000_000)

    np.random.seed(st.session_state.eq_seed)
    random.seed(st.session_state.eq_seed)

    # -------------------------------------------------
    # HELPERS
    # -------------------------------------------------
    def start_timer(q):
        st.session_state[f"eq_start_{q}"] = time.time()

    def time_left(q, limit=70):
        return max(0, limit - int(time.time() - st.session_state[f"eq_start_{q}"]))

    def shuffle_answers(correct, scale=0.2):
        noise = max(abs(correct) * scale, 0.05)
        answers = [
            correct,
            correct + random.uniform(-noise, noise),
            correct + random.uniform(-noise, noise),
        ]
        random.shuffle(answers)
        return answers

    # -------------------------------------------------
    # SESSION STATE
    # -------------------------------------------------
    if "eq_q" not in st.session_state:
        st.session_state.eq_q = 1
        st.session_state.eq_score = 0

    # -------------------------------------------------
    # COMPANY DATA
    # -------------------------------------------------
    share_price = round(np.random.uniform(20, 60), 2)
    shares_outstanding = np.random.randint(50, 150) * 1_000_000

    net_income = np.random.randint(200, 500) * 1_000_000
    equity = np.random.randint(1_500, 3_000) * 1_000_000

    sales = np.random.randint(3_000, 6_000) * 1_000_000
    variable_costs = sales * np.random.uniform(0.45, 0.6)
    EBIT = np.random.randint(600, 1_000) * 1_000_000
    interest = np.random.randint(120, 220) * 1_000_000
    taxes = 0.30
    EBT = EBIT - interest

    depreciation = np.random.randint(120, 220) * 1_000_000
    wc_inv = np.random.randint(-80, 80) * 1_000_000
    capex = np.random.randint(250, 400) * 1_000_000
    net_borrowing = np.random.randint(-100, 150) * 1_000_000

    Ke = round(np.random.uniform(0.09, 0.13), 3)
    g = round(np.random.uniform(0.02, 0.04), 3)
    payout = round(np.random.uniform(0.3, 0.5), 2)

    # Preferred stock
    pref_div = np.random.uniform(3, 6)
    pref_k = round(np.random.uniform(0.06, 0.08), 3)
    pref_face = 100

    cash = np.random.randint(300, 600) * 1_000_000
    debt_mv = np.random.randint(1_000, 2_000) * 1_000_000
    pref_mv = np.random.randint(300, 600) * 1_000_000

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------
    st.subheader("📘 Equity Valuation – Integrated CFA Problem")
    st.caption("One vignette • 70 seconds per question • High-level integration")

    with st.expander("📊 Company Financial Data"):
        st.write(f"Share Price: {share_price}")
        st.write(f"Shares Outstanding: {shares_outstanding:,}")
        st.write(f"Net Income: {net_income:,}")
        st.write(f"Equity: {equity:,}")
        st.write(f"Sales: {sales:,}")
        st.write(f"Variable Costs: {int(variable_costs):,}")
        st.write(f"EBIT: {EBIT:,}")
        st.write(f"Interest: {interest:,}")
        st.write(f"Ke: {Ke}, g: {g}, Payout: {payout}")

    # -------------------------------------------------
    # Q1 – MARKET VALUE
    # -------------------------------------------------
    if st.session_state.eq_q == 1:
        st.subheader("❓ Q1: Market Value of Equity")

        if "eq_start_1" not in st.session_state:
            start_timer(1)

        st.warning(f"⏱ {time_left(1)} seconds")

        MV = share_price * shares_outstanding
        options = shuffle_answers(MV)

        choice = st.radio("Market value of the company:", [round(o/1e9,2) for o in options])

        if st.button("Submit Q1", key="eq1"):
            if abs(choice*1e9 - MV) < 5e7:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 2

    # -------------------------------------------------
    # Q2 – ROE
    # -------------------------------------------------
    if st.session_state.eq_q == 2:
        st.subheader("❓ Q2: Return on Equity")

        if "eq_start_2" not in st.session_state:
            start_timer(2)

        ROE = net_income / equity
        options = shuffle_answers(ROE)

        choice = st.radio("ROE:", [round(o,4) for o in options])

        if st.button("Submit Q2", key="eq2"):
            if abs(choice - ROE) < 0.002:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 3

    # -------------------------------------------------
    # Q3 – OPERATING, FINANCIAL & TOTAL LEVERAGE
    # -------------------------------------------------
    if st.session_state.eq_q == 3:
        st.subheader("❓ Q3: Degree of Total Leverage")

        if "eq_start_3" not in st.session_state:
            start_timer(3)

        DTL = (sales - variable_costs) / EBT
        options = shuffle_answers(DTL)

        choice = st.radio("DTL:", [round(o,2) for o in options])

        if st.button("Submit Q3", key="eq3"):
            st.latex(r"DTL = \frac{Sales - Variable\ Costs}{EBT}")
            if abs(choice - DTL) < 0.2:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 4

    # -------------------------------------------------
    # Q4 – GORDON GROWTH
    # -------------------------------------------------
    if st.session_state.eq_q == 4:
        st.subheader("❓ Q4: Gordon Growth Model")

        if "eq_start_4" not in st.session_state:
            start_timer(4)

        D1 = (net_income / shares_outstanding) * payout * (1 + g)
        V0 = D1 / (Ke - g)

        options = shuffle_answers(V0)

        choice = st.radio("Intrinsic value per share:", [round(o,2) for o in options])

        if st.button("Submit Q4", key="eq4"):
            if abs(choice - V0) < 2:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 5

    # -------------------------------------------------
    # Q5 – FCFF (USING EBIT)
    # -------------------------------------------------
    if st.session_state.eq_q == 5:
        st.subheader("❓ Q5: FCFF (Using EBIT)")

        if "eq_start_5" not in st.session_state:
            start_timer(5)

        FCFF = EBIT*(1-taxes) + depreciation - wc_inv - capex
        options = shuffle_answers(FCFF)

        choice = st.radio("FCFF:", [round(o/1e6,1) for o in options])

        if st.button("Submit Q5", key="eq5"):
            if abs(choice*1e6 - FCFF) < 5e7:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 6

    # -------------------------------------------------
    # Q6 – FCFE
    # -------------------------------------------------
    if st.session_state.eq_q == 6:
        st.subheader("❓ Q6: Free Cash Flow to Equity")

        if "eq_start_6" not in st.session_state:
            start_timer(6)

        FCFE = FCFF - interest*(1-taxes) + net_borrowing
        options = shuffle_answers(FCFE)

        choice = st.radio("FCFE:", [round(o/1e6,1) for o in options])

        if st.button("Submit Q6", key="eq6"):
            if abs(choice*1e6 - FCFE) < 5e7:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 7

    # -------------------------------------------------
    # Q7 – MULTIPLES
    # -------------------------------------------------
    if st.session_state.eq_q == 7:
        st.subheader("❓ Q7: Trailing P/E Multiple")

        if "eq_start_7" not in st.session_state:
            start_timer(7)

        trailing_PE = (payout * (1+g)) / (Ke - g)
        options = shuffle_answers(trailing_PE)

        choice = st.radio("Trailing P/E:", [round(o,2) for o in options])

        if st.button("Submit Q7", key="eq7"):
            if abs(choice - trailing_PE) < 0.3:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 8

    # -------------------------------------------------
    # Q8 – ENTERPRISE VALUE
    # -------------------------------------------------
    if st.session_state.eq_q == 8:
        st.subheader("❓ Q8: Enterprise Value")

        if "eq_start_8" not in st.session_state:
            start_timer(8)

        EV = MV + debt_mv + pref_mv - cash
        options = shuffle_answers(EV)

        choice = st.radio("Enterprise Value:", [round(o/1e9,2) for o in options])

        if st.button("Submit Q8", key="eq8"):
            if abs(choice*1e9 - EV) < 1e8:
                st.success("Correct")
                st.session_state.eq_score += 1
            else:
                st.error("Incorrect")
            st.session_state.eq_q = 9

    # -------------------------------------------------
    # FINAL
    # -------------------------------------------------
    if st.session_state.eq_q > 8:
        st.balloons()
        st.header("🏁 Finished – Equity Valuation")
        st.metric("Score", f"{st.session_state.eq_score} / 8")

        st.markdown("""
        🔥 **CFA-Level Equity Mastery**
        - Accounting → Cash flows → Valuation  
        - Leverage intuition  
        - Absolute & relative valuation  
        - Equity vs enterprise value  
        """)

def pm_tab():

    import numpy as np
    import random
    import time
    import streamlit as st

    # -------------------------------------------------
    # SEED
    # -------------------------------------------------
    if "pm_seed" not in st.session_state:
        st.session_state.pm_seed = np.random.randint(0, 1_000_000)

    np.random.seed(st.session_state.pm_seed)
    random.seed(st.session_state.pm_seed)

    # -------------------------------------------------
    # HELPERS
    # -------------------------------------------------
    def start_timer(q):
        st.session_state[f"pm_start_{q}"] = time.time()

    def time_left(q, limit=70):
        return max(0, limit - int(time.time() - st.session_state[f"pm_start_{q}"]))

    def shuffle_answers(correct, scale=0.25):
        noise = max(abs(correct) * scale, 0.01)
        answers = [
            correct,
            correct + random.uniform(-noise, noise),
            correct + random.uniform(-noise, noise),
        ]
        random.shuffle(answers)
        return answers

    # -------------------------------------------------
    # SESSION STATE
    # -------------------------------------------------
    if "pm_q" not in st.session_state:
        st.session_state.pm_q = 1
        st.session_state.pm_score = 0

    # -------------------------------------------------
    # MARKET & ASSET DATA (CFA STYLE)
    # -------------------------------------------------
    RFR = round(np.random.uniform(0.02, 0.04), 3)
    Rm = round(np.random.uniform(0.08, 0.10), 3)

    sigma_m = round(np.random.uniform(0.14, 0.18), 3)

    wA, wB = 0.6, 0.4
    sigma_A = round(np.random.uniform(0.16, 0.20), 3)
    sigma_B = round(np.random.uniform(0.10, 0.14), 3)
    rho_AB = round(np.random.uniform(0.25, 0.50), 2)

    beta_A = round(np.random.uniform(1.1, 1.3), 2)
    beta_B = round(np.random.uniform(0.7, 0.9), 2)

    Rp_realized = round(np.random.uniform(0.085, 0.11), 3)

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------
    st.subheader("📘 Portfolio Management – Integrated CFA Problem")
    st.caption("One vignette • Official CFA formulas • Risk, Return & Performance")

    with st.expander("📊 Market & Portfolio Inputs"):
        st.write(f"Risk-Free Rate (RFR): {RFR}")
        st.write(f"Market Return: {Rm}")
        st.write(f"Market Volatility: {sigma_m}")
        st.write(f"σA: {sigma_A}, σB: {sigma_B}")
        st.write(f"Correlation (A,B): {rho_AB}")
        st.write(f"βA: {beta_A}, βB: {beta_B}")
        st.write(f"Realized Portfolio Return: {Rp_realized}")

    # -------------------------------------------------
    # Q1 – PORTFOLIO STANDARD DEVIATION (COVARIANCE)
    # -------------------------------------------------
    if st.session_state.pm_q == 1:
        st.subheader("❓ Q1: Portfolio Standard Deviation")

        if "pm_start_1" not in st.session_state:
            start_timer(1)

        st.warning(f"⏱ {time_left(1)} seconds")

        cov_AB = rho_AB * sigma_A * sigma_B

        sigma_p = np.sqrt(
            wA**2 * sigma_A**2 +
            wB**2 * sigma_B**2 +
            2 * wA * wB * cov_AB
        )

        options = shuffle_answers(sigma_p)

        choice = st.radio("Portfolio σ:", [round(o,4) for o in options])

        if st.button("Submit Q1", key="pm1"):
            st.latex(r"\sigma_p=\sqrt{w_A^2\sigma_A^2+w_B^2\sigma_B^2+2w_Aw_BCov_{AB}}")
            if abs(choice - sigma_p) < 0.01:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 2

    # -------------------------------------------------
    # Q2 – EXPECTED RETURN USING SHARPE (CFA)
    # -------------------------------------------------
    if st.session_state.pm_q == 2:
        st.subheader("❓ Q2: Expected Return of the Portfolio")

        if "pm_start_2" not in st.session_state:
            start_timer(2)

        sharpe_market = (Rm - RFR) / sigma_m

        Rp_expected = RFR + sharpe_market * sigma_p

        options = shuffle_answers(Rp_expected)

        choice = st.radio("Expected return:", [round(o,4) for o in options])

        if st.button("Submit Q2", key="pm2"):
            st.latex(r"E(R_p)=RFR + Sharpe_{market}\times\sigma_p")
            if abs(choice - Rp_expected) < 0.01:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 3

    # -------------------------------------------------
    # Q3 – TOTAL RISK DECOMPOSITION
    # -------------------------------------------------
    if st.session_state.pm_q == 3:
        st.subheader("❓ Q3: Total Risk Decomposition")

        if "pm_start_3" not in st.session_state:
            start_timer(3)

        systematic = beta_A * sigma_m
        total_risk = sigma_A
        unsystematic = np.sqrt(max(total_risk**2 - systematic**2, 0))

        options = shuffle_answers(unsystematic)

        choice = st.radio("Unsystematic risk:", [round(o,4) for o in options])

        if st.button("Submit Q3", key="pm3"):
            st.latex(r"\text{Total Risk = Systematic + Unsystematic}")
            if abs(choice - unsystematic) < 0.02:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 4

    # -------------------------------------------------
    # Q4 – PORTFOLIO BETA (CFA)
    # -------------------------------------------------
    if st.session_state.pm_q == 4:
        st.subheader("❓ Q4: Portfolio Beta")

        if "pm_start_4" not in st.session_state:
            start_timer(4)

        beta_p = wA * beta_A + wB * beta_B

        options = shuffle_answers(beta_p)

        choice = st.radio("βₚ:", [round(o,3) for o in options])

        if st.button("Submit Q4", key="pm4"):
            st.latex(r"\beta_p=\sum w_i\beta_i")
            if abs(choice - beta_p) < 0.05:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 5

    # -------------------------------------------------
    # Q5 – SECURITY MARKET LINE (CAPM)
    # -------------------------------------------------
    if st.session_state.pm_q == 5:
        st.subheader("❓ Q5: Expected Return via SML (CAPM)")

        if "pm_start_5" not in st.session_state:
            start_timer(5)

        Rp_capm = RFR + (Rm - RFR) * beta_p

        options = shuffle_answers(Rp_capm)

        choice = st.radio("CAPM return:", [round(o,4) for o in options])

        if st.button("Submit Q5", key="pm5"):
            st.latex(r"E(R)=RFR+(R_m-RFR)\beta")
            if abs(choice - Rp_capm) < 0.01:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 6

    # -------------------------------------------------
    # Q6 – SHARPE RATIO
    # -------------------------------------------------
    if st.session_state.pm_q == 6:
        st.subheader("❓ Q6: Sharpe Ratio")

        if "pm_start_6" not in st.session_state:
            start_timer(6)

        sharpe_p = (Rp_realized - RFR) / sigma_p

        options = shuffle_answers(sharpe_p)

        choice = st.radio("Sharpe:", [round(o,3) for o in options])

        if st.button("Submit Q6", key="pm6"):
            st.latex(r"Sharpe=\frac{R_p-RFR}{\sigma_p}")
            if abs(choice - sharpe_p) < 0.05:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 7

    # -------------------------------------------------
    # Q7 – TREYNOR & JENSEN
    # -------------------------------------------------
    if st.session_state.pm_q == 7:
        st.subheader("❓ Q7: Jensen’s Alpha")

        if "pm_start_7" not in st.session_state:
            start_timer(7)

        alpha = Rp_realized - Rp_capm

        options = shuffle_answers(alpha)

        choice = st.radio("Alpha:", [round(o,4) for o in options])

        if st.button("Submit Q7", key="pm7"):
            st.latex(r"\alpha=R_p-[RFR+(R_m-RFR)\beta]")
            if abs(choice - alpha) < 0.01:
                st.success("Correct")
                st.session_state.pm_score += 1
            else:
                st.error("Incorrect")
            st.session_state.pm_q = 8

    # -------------------------------------------------
    # FINAL
    # -------------------------------------------------
    if st.session_state.pm_q > 7:
        st.balloons()
        st.header("🏁 Finished – Portfolio Management")
        st.metric("Score", f"{st.session_state.pm_score} / 7")

        st.markdown("""
        🔥 **CFA Portfolio Management – Complete Integration**
        - Covariance vs correlation  
        - CML vs SML  
        - CAPM & beta mechanics  
        - Risk decomposition  
        - Performance attribution  
        """)

def alternatives_tab():

    import numpy as np
    import random
    import time
    import streamlit as st

    # -------------------------------------------------
    # SEED
    # -------------------------------------------------
    if "alt_seed" not in st.session_state:
        st.session_state.alt_seed = np.random.randint(0, 1_000_000)

    np.random.seed(st.session_state.alt_seed)
    random.seed(st.session_state.alt_seed)

    # -------------------------------------------------
    # HELPERS
    # -------------------------------------------------
    def start_timer(q):
        st.session_state[f"alt_start_{q}"] = time.time()

    def time_left(q, limit=80):
        return max(0, limit - int(time.time() - st.session_state[f"alt_start_{q}"]))

    def shuffle_answers(correct, scale=0.2):
        noise = max(abs(correct) * scale, 0.02)
        answers = [
            correct,
            correct + random.uniform(-noise, noise),
            correct + random.uniform(-noise, noise),
        ]
        random.shuffle(answers)
        return answers

    # -------------------------------------------------
    # SESSION STATE
    # -------------------------------------------------
    if "alt_q" not in st.session_state:
        st.session_state.alt_q = 1
        st.session_state.alt_score = 0

    # -------------------------------------------------
    # VIGNETTE DATA (CFA STYLE)
    # -------------------------------------------------
    investment = 15_000_000
    fof_allocation = 0.75
    thf_return = 0.17

    fof_mgmt = 0.01
    fof_incentive = 0.10

    hf_mgmt = 0.02
    hf_incentive = 0.20

    hurdle = 0.06

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------
    st.subheader("📘 Alternative Investments – Integrated CFA Problem")
    st.caption("Fees • Hurdles • MOIC • Real Estate Valuation")

    with st.expander("📊 Fund Structure & Inputs"):
        st.write(f"Investment: ${investment:,.0f}")
        st.write(f"Allocation to Hedge Fund: {fof_allocation*100:.0f}%")
        st.write(f"HF Gross Return: {thf_return*100:.1f}%")
        st.write("FOF Fees: 1 & 10")
        st.write("Hedge Fund Fees: 2 & 20")
        st.write(f"Hurdle Rate: {hurdle*100:.1f}%")

    # -------------------------------------------------
    # Q1 – FUND OF FUNDS NET RETURN
    # -------------------------------------------------
    if st.session_state.alt_q == 1:
        st.subheader("❓ Q1: Net-of-Fees Return (FOF → Hedge Fund)")

        if "alt_start_1" not in st.session_state:
            start_timer(1)

        st.warning(f"⏱ {time_left(1)} seconds")

        capital_to_hf = investment * fof_allocation

        hf_mgmt_fee = capital_to_hf * hf_mgmt
        hf_profit = capital_to_hf * thf_return
        hf_incentive_fee = hf_profit * hf_incentive

        hf_net = hf_profit - hf_mgmt_fee - hf_incentive_fee

        fof_mgmt_fee = investment * fof_mgmt
        fof_incentive_fee = hf_net * fof_incentive

        net_profit = hf_net - fof_mgmt_fee - fof_incentive_fee
        net_return = net_profit / investment

        options = shuffle_answers(net_return)

        choice = st.radio(
            "Net return to investor:",
            [round(o*100,2) for o in options]
        )

        if st.button("Submit Q1", key="alt1"):
            if abs(choice/100 - net_return) < 0.005:
                st.success("Correct")
                st.session_state.alt_score += 1
            else:
                st.error("Incorrect")
            st.session_state.alt_q = 2

    # -------------------------------------------------
    # Q2 – HARD HURDLE INCENTIVE FEE
    # -------------------------------------------------
    if st.session_state.alt_q == 2:
        st.subheader("❓ Q2: Incentive Fee with Hard Hurdle")

        if "alt_start_2" not in st.session_state:
            start_timer(2)

        initial = 10_000_000
        ending = 11_800_000
        mgmt_fee = ending * 0.02

        net_before_incentive = ending - mgmt_fee - initial
        excess_return = max(net_before_incentive - initial * hurdle, 0)
        incentive_fee = excess_return * 0.20

        net_return = (net_before_incentive - incentive_fee) / initial

        options = shuffle_answers(net_return)

        choice = st.radio(
            "Net-of-fees return:",
            [round(o*100,2) for o in options]
        )

        if st.button("Submit Q2", key="alt2"):
            if abs(choice/100 - net_return) < 0.005:
                st.success("Correct")
                st.session_state.alt_score += 1
            else:
                st.error("Incorrect")
            st.session_state.alt_q = 3

    # -------------------------------------------------
    # Q3 – MOIC
    # -------------------------------------------------
    if st.session_state.alt_q == 3:
        st.subheader("❓ Q3: Multiple of Invested Capital (MOIC)")

        if "alt_start_3" not in st.session_state:
            start_timer(3)

        realized = 18_000_000
        unrealized = 6_000_000
        invested = 15_000_000

        MOIC = (realized + unrealized) / invested

        options = shuffle_answers(MOIC)

        choice = st.radio("MOIC:", [round(o,2) for o in options])

        if st.button("Submit Q3", key="alt3"):
            st.latex(r"MOIC=\frac{Realized+Unrealized}{Invested}")
            if abs(choice - MOIC) < 0.1:
                st.success("Correct")
                st.session_state.alt_score += 1
            else:
                st.error("Incorrect")
            st.session_state.alt_q = 4

    # -------------------------------------------------
    # Q4 – REAL ESTATE CAP RATE
    # -------------------------------------------------
    if st.session_state.alt_q == 4:
        st.subheader("❓ Q4: Real Estate Capitalization Rate")

        if "alt_start_4" not in st.session_state:
            start_timer(4)

        NOI = 4_200_000
        property_value = 70_000_000

        cap_rate = NOI / property_value

        options = shuffle_answers(cap_rate)

        choice = st.radio("Cap Rate:", [round(o*100,2) for o in options])

        if st.button("Submit Q4", key="alt4"):
            st.latex(r"Cap\ Rate=\frac{NOI}{Value}")
            if abs(choice/100 - cap_rate) < 0.005:
                st.success("Correct")
                st.session_state.alt_score += 1
            else:
                st.error("Incorrect")
            st.session_state.alt_q = 5

    # -------------------------------------------------
    # Q5 – CONCEPTUAL (PE FEES)
    # -------------------------------------------------
    if st.session_state.alt_q == 5:
        st.subheader("❓ Q5: Private Equity Fee Structure")

        if "alt_start_5" not in st.session_state:
            start_timer(5)

        choice = st.radio(
            "Which statement is most accurate?",
            [
                "LPs earn incentive fees before GPs recover capital",
                "GPs earn incentive fees only after LPs recover capital",
                "Management fees are typically 20–30% of committed capital",
            ]
        )

        if st.button("Submit Q5", key="alt5"):
            if choice.startswith("GPs earn incentive fees only"):
                st.success("Correct")
                st.session_state.alt_score += 1
            else:
                st.error("Incorrect")
            st.session_state.alt_q = 6

    # -------------------------------------------------
    # FINAL
    # -------------------------------------------------
    if st.session_state.alt_q > 5:
        st.balloons()
        st.header("🏁 Finished – Alternative Investments")
        st.metric("Score", f"{st.session_state.alt_score} / 5")

        st.markdown("""
        🔥 **CFA Alternative Investments Mastery**
        - Hedge fund & FOF fee mechanics  
        - Hard hurdle logic  
        - Private equity MOIC  
        - Real estate valuation via cap rate  
        - CFA-style conceptual traps  
        """)



tabs = st.tabs([
    "QM–Rates",
    "Equity",
    "Fixed Income",
    "Portfolio Management",
    "Alternatives",
])

with tabs[0]:
    qm_rates_tab()

with tabs[1]:
    equity_tab()

with tabs[2]:
    fixed_income_tab()
    
with tabs[3]:    
    pm_tab()
    
with tabs[4]:     
    alternatives_tab()
