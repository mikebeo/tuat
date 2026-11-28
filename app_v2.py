import streamlit as st

# ==========================================
# FINORA - Alternative Streamlit UI/UX
# Same financial functions and dataset as the original app.
# Only the user interface and interaction layout are redesigned.
# ==========================================

NCB_RATES = {
    1: 4.60,
    3: 4.75,
    6: 5.60,
    9: 5.60,
    12: 5.80,
    18: 6.20,
    24: 6.30,
    36: 6.30
}


# ==========================================
# FINANCIAL FUNCTIONS - UNCHANGED
# ==========================================

def calculate_simple_interest(principal, rate_pct, months):
    """Calculate simple interest: A = P * (1 + r * t)."""
    time_years = months / 12.0
    rate_decimal = rate_pct / 100.0
    final_amount = principal * (1 + rate_decimal * time_years)
    interest_earned = final_amount - principal
    return final_amount, interest_earned


def calculate_compound_interest(principal, rate_pct, months):
    """Calculate compound interest: A = P * (1 + r) ** t."""
    time_years = months / 12.0
    rate_decimal = rate_pct / 100.0
    final_amount = principal * ((1 + rate_decimal) ** time_years)
    interest_earned = final_amount - principal
    return final_amount, interest_earned


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="FINORA | Savings Planner",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling for this alternative design.
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .stApp {
            background: #f5f7fb;
        }

        [data-testid="stSidebar"] {
            background: #101b2d;
        }

        [data-testid="stSidebar"] * {
            color: #edf3fb;
        }

        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
            color: #d5deeb !important;
        }

        .brand-kicker {
            color: #7dd3b0;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            margin-bottom: 0.25rem;
        }

        .hero-title {
            color: #142238;
            font-family: 'Manrope', sans-serif;
            font-size: 2.45rem;
            font-weight: 800;
            letter-spacing: -0.05em;
            line-height: 1.1;
            margin: 0;
        }

        .hero-copy {
            color: #64748b;
            font-size: 1rem;
            margin-top: 0.65rem;
            margin-bottom: 1.4rem;
        }

        .section-label {
            color: #64748b;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.13em;
            text-transform: uppercase;
            margin-bottom: 0.4rem;
        }

        .panel {
            background: #ffffff;
            border: 1px solid #e5eaf2;
            border-radius: 18px;
            padding: 1.25rem 1.35rem;
            box-shadow: 0 8px 24px rgba(20, 34, 56, 0.045);
        }

        .result-panel {
            background: linear-gradient(135deg, #142b3f 0%, #173e45 100%);
            border: 1px solid #214b51;
            border-radius: 20px;
            padding: 1.5rem 1.6rem;
            color: #f7fffc;
            box-shadow: 0 12px 30px rgba(20, 43, 63, 0.12);
        }

        .result-panel .eyebrow {
            color: #9bd9c4;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.15em;
            text-transform: uppercase;
        }

        .result-panel .amount {
            color: #ffffff;
            font-family: 'Manrope', sans-serif;
            font-size: clamp(2rem, 4vw, 3rem);
            font-weight: 800;
            letter-spacing: -0.045em;
            margin-top: 0.35rem;
            overflow-wrap: anywhere;
        }

        .result-panel .subcopy {
            color: #c0d7d4;
            font-size: 0.9rem;
            margin-top: 0.25rem;
        }

        .mini-card {
            background: #ffffff;
            border: 1px solid #e5eaf2;
            border-radius: 16px;
            padding: 1rem 1.1rem;
            min-height: 108px;
        }

        .mini-label {
            color: #718096;
            font-size: 0.78rem;
            font-weight: 600;
            margin-bottom: 0.45rem;
        }

        .mini-value {
            color: #17263d;
            font-family: 'Manrope', sans-serif;
            font-size: 1.35rem;
            font-weight: 800;
            overflow-wrap: anywhere;
        }

        div.stButton > button[kind="primary"] {
            background: #087f68;
            border: 1px solid #087f68;
            border-radius: 11px;
            color: white;
            font-weight: 700;
            min-height: 3rem;
        }

        div.stButton > button[kind="primary"]:hover {
            background: #066b58;
            border-color: #066b58;
        }

        div[data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid #e5eaf2;
            border-radius: 15px;
            padding: 1rem 1.1rem;
        }

        .footnote {
            color: #7b8798;
            font-size: 0.78rem;
            line-height: 1.5;
        }

        #MainMenu, footer {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# SIDEBAR - SAVINGS SETUP
# ==========================================

with st.sidebar:
    st.markdown(
        """
        <div style="padding: 0.5rem 0 1.2rem 0;">
            <div style="font-size:2rem;font-weight:800;letter-spacing:-0.06em;">
                ◈ FINORA
            </div>
            <div style="color:#a9bacd;font-size:0.82rem;">
                PERSONAL SAVINGS PLANNER
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Build your savings plan")
    st.caption("Enter your deposit details to estimate your future balance.")

    principal = st.number_input(
        "Initial deposit",
        min_value=0.01,
        value=10_000_000.00,
        step=100_000.00,
        format="%.2f"
    )

    rate_mode = st.selectbox(
        "Interest rate source",
        ["Bank-Based (NCB)", "Custom Rate"],
        help="Choose a reference bank rate or enter your own annual rate."
    )

    if rate_mode == "Bank-Based (NCB)":
        months = st.selectbox(
            "Deposit term",
            options=sorted(NCB_RATES.keys()),
            format_func=lambda month: f"{month} months"
        )
        rate_pct = NCB_RATES[months]
        st.info(f"NCB reference rate: **{rate_pct:.2f}% p.a.**")
    else:
        months = st.number_input(
            "Deposit term (months)",
            min_value=1,
            value=3,
            step=1
        )
        rate_pct = st.number_input(
            "Annual interest rate (% p.a.)",
            min_value=0.0,
            value=1.0,
            step=0.1,
            format="%.2f",
            help="Example: enter 6.0 for 6% per year."
        )

    calculation_method = st.selectbox(
        "Calculation method",
        ["Simple Interest", "Compound Interest"]
    )

    st.markdown("---")
    calculate_clicked = st.button(
        "Calculate my savings  →",
        type="primary",
        use_container_width=True
    )

    st.markdown(
        """
        <div class="footnote" style="margin-top:1rem;">
            FINORA is an educational calculator. Estimates are not bank
            quotations or financial guarantees.
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# MAIN CONTENT
# ==========================================

st.markdown('<div class="brand-kicker">SMARTER SAVING STARTS HERE</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Plan today.<br>Grow tomorrow.</h1>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-copy">Explore how your savings could grow over time with a clear, simple estimate.</div>',
    unsafe_allow_html=True
)

top_left, top_right = st.columns([1.35, 1])

with top_left:
    st.markdown('<div class="section-label">Your selected plan</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(f"**Deposit amount**  \n{principal:,.2f}")
    st.markdown(f"**Interest source**  \n{rate_mode}")
    st.markdown(f"**Calculation method**  \n{calculation_method}")
    st.markdown(f"**Duration**  \n{int(months)} month(s)")
    st.markdown('</div>', unsafe_allow_html=True)

with top_right:
    st.markdown('<div class="section-label">Annual interest rate</div>', unsafe_allow_html=True)
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(
        f'<div style="font-family:Manrope,sans-serif;font-size:2.6rem;'
        f'font-weight:800;color:#087f68;letter-spacing:-0.05em;">'
        f'{rate_pct:.2f}%</div>',
        unsafe_allow_html=True
    )
    st.caption("Per year (p.a.)")
    if rate_mode == "Bank-Based (NCB)":
        st.caption("National Citizen Bank reference dataset")
    else:
        st.caption("User-defined annual rate")
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")


# ==========================================
# RESULTS - ONLY UPDATE AFTER BUTTON CLICK
# ==========================================

if "finora_result" not in st.session_state:
    st.session_state.finora_result = None

if calculate_clicked:
    if principal <= 0:
        st.error("The initial deposit must be greater than zero.")
    elif int(months) <= 0:
        st.error("The savings duration must be at least one month.")
    elif rate_pct < 0:
        st.error("The annual interest rate cannot be negative.")
    else:
        if calculation_method == "Simple Interest":
            final_amount, interest_earned = calculate_simple_interest(
                principal, rate_pct, int(months)
            )
        else:
            final_amount, interest_earned = calculate_compound_interest(
                principal, rate_pct, int(months)
            )

        st.session_state.finora_result = {
            "principal": principal,
            "rate_mode": rate_mode,
            "months": int(months),
            "rate_pct": rate_pct,
            "method": calculation_method,
            "final_amount": final_amount,
            "interest_earned": interest_earned
        }

result = st.session_state.finora_result

if result is None:
    st.markdown(
        """
        <div class="result-panel">
            <div class="eyebrow">Your savings forecast</div>
            <div style="font-family:Manrope,sans-serif;font-size:1.5rem;
                        font-weight:700;margin-top:0.6rem;">
                Your result will appear here.
            </div>
            <div class="subcopy">
                Adjust your plan in the sidebar, then select
                <b>Calculate my savings</b> to see the estimated final balance.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.markdown('<div class="section-label">Your savings forecast</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="result-panel">
            <div class="eyebrow">Estimated final balance</div>
            <div class="amount">{result["final_amount"]:,.2f}</div>
            <div class="subcopy">
                Estimated total after {result["months"]} month(s)
                using {result["method"].lower()}.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Initial principal", f'{result["principal"]:,.2f}')
    with metric2:
        st.metric("Interest earned", f'{result["interest_earned"]:,.2f}')
    with metric3:
        st.metric("Annual rate", f'{result["rate_pct"]:.2f}%')

    st.markdown("#### Calculation breakdown")
    st.markdown('<div class="panel">', unsafe_allow_html=True)

    detail_left, detail_right = st.columns(2)
    with detail_left:
        st.write("**Interest rate mode**")
        st.write(result["rate_mode"])
        st.write("**Calculation method**")
        st.write(result["method"])
    with detail_right:
        st.write("**Savings duration**")
        st.write(f'{result["months"]} month(s)')
        st.write("**Bank reference**")
        if result["rate_mode"] == "Bank-Based (NCB)":
            st.write("National Citizen Bank (NCB)")
        else:
            st.write("N/A — Custom Plan")

    st.markdown('</div>', unsafe_allow_html=True)

    with st.expander("How was this calculated?"):
        time_years = result["months"] / 12.0
        rate_decimal = result["rate_pct"] / 100.0

        st.write(f'Principal (P): {result["principal"]:,.2f}')
        st.write(f'Annual rate (r): {rate_decimal:.6f}')
        st.write(f'Time (t): {result["months"]} / 12 = {time_years:.4f} year(s)')

        if result["method"] == "Simple Interest":
            st.latex(r"A = P(1 + rt)")
            st.write("Interest is calculated only on the original principal.")
        else:
            st.latex(r"A = P(1 + r)^t")
            st.write(
                "Compound interest uses the annual-compounding formula. "
                "Fractional-year durations are calculated mathematically."
            )

    if result["rate_mode"] == "Bank-Based (NCB)":
        st.warning(
            "The NCB dataset is labelled Q1 2024 and is a historical reference, "
            "not a verified current bank quotation. Actual rates and deposit "
            "conditions may differ."
        )

st.markdown("---")
st.markdown(
    '<div class="footnote">FINORA · Personal Savings Planner · Built with Python and Streamlit'
    '<br>Estimates exclude taxes, fees, early-withdrawal penalties, and promotional conditions.</div>',
    unsafe_allow_html=True
)
