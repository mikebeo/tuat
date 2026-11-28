import streamlit as st

# ==========================================
# FINORA - Modern Fintech UI/UX
# Same financial functions and dataset as the original app.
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

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

        :root {
            --bg-main: #f8fafc;
            --bg-card: #ffffff;
            --bg-sidebar: #0b1120;
            --text-primary: #0f172a;
            --text-secondary: #64748b;
            --border-subtle: #e2e8f0;
            --accent: #10b981;
            --accent-dark: #059669;
        }

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: var(--text-primary);
        }

        .stApp {
            background: radial-gradient(circle at 90% 0%, #ecfdf5 0%, #f8fafc 40%, #f8fafc 100%);
        }

        .block-container {
            padding-top: 2.2rem;
            padding-bottom: 3rem;
            max-width: 1120px;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0b1120 0%, #0f172a 100%);
            border-right: 1px solid #1e293b;
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] .stCaption {
            color: #e2e8f0 !important;
        }

        [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
            font-size: 0.82rem;
            font-weight: 500;
            color: #94a3b8 !important;
            margin-bottom: 0.25rem;
        }

        /* Sidebar Inputs */
        [data-testid="stSidebar"] input,
        [data-testid="stSidebar"] [data-baseweb="select"] > div {
            background-color: #1e293b !important;
            border: 1px solid #334155 !important;
            color: #f8fafc !important;
            border-radius: 10px !important;
        }

        [data-testid="stSidebar"] [data-baseweb="select"] span {
            color: #f8fafc !important;
        }

        /* Primary Button */
        div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            border: none;
            border-radius: 12px;
            color: #ffffff !important;
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 700;
            font-size: 0.95rem;
            padding: 0.7rem 1rem;
            box-shadow: 0 8px 20px -4px rgba(16, 185, 129, 0.4);
            transition: all 0.2s ease;
        }

        div.stButton > button[kind="primary"]:hover {
            transform: translateY(-1px);
            box-shadow: 0 12px 24px -4px rgba(16, 185, 129, 0.55);
        }

        /* Typography */
        .brand-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: #ecfdf5;
            color: #059669;
            border: 1px solid #a7f3d0;
            padding: 0.3rem 0.75rem;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            margin-bottom: 0.85rem;
        }

        .hero-title {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 2.35rem;
            font-weight: 800;
            letter-spacing: -0.04em;
            line-height: 1.15;
            color: #0f172a;
            margin: 0;
        }

        .hero-subtitle {
            color: #64748b;
            font-size: 1rem;
            margin-top: 0.5rem;
            margin-bottom: 1.75rem;
        }

        .section-heading {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: #64748b;
            margin: 0 0 0.75rem 0;
        }

        /* Plan Summary Strip */
        .plan-strip {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1rem;
            margin-bottom: 1.5rem;
        }

        .plan-item {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 1rem 1.15rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
        }

        .plan-item-label {
            font-size: 0.75rem;
            font-weight: 500;
            color: #64748b;
            margin-bottom: 0.35rem;
        }

        .plan-item-value {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.05rem;
            font-weight: 700;
            color: #0f172a;
            font-variant-numeric: tabular-nums;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .plan-item-value.accent {
            color: #059669;
        }

        /* Hero Result Card */
        .result-card {
            background: linear-gradient(135deg, #0f172a 0%, #111827 55%, #064e3b 100%);
            border: 1px solid #1e293b;
            border-radius: 22px;
            padding: 1.85rem 2rem;
            color: #ffffff;
            box-shadow: 0 20px 40px -15px rgba(15, 23, 42, 0.28);
            margin-bottom: 1.25rem;
        }

        .result-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.5rem;
        }

        .result-eyebrow {
            color: #94a3b8;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }

        .growth-pill {
            background: rgba(16, 185, 129, 0.16);
            border: 1px solid rgba(52, 211, 153, 0.35);
            color: #6ee7b7;
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 0.8rem;
            font-weight: 700;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            font-variant-numeric: tabular-nums;
        }

        .result-amount {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: clamp(2.1rem, 4.2vw, 3.25rem);
            font-weight: 800;
            letter-spacing: -0.04em;
            color: #ffffff;
            margin: 0.5rem 0 0.35rem 0;
            font-variant-numeric: tabular-nums;
            overflow-wrap: anywhere;
        }

        .result-sub {
            color: #cbd5e1;
            font-size: 0.92rem;
        }

        /* Composition Bar */
        .bar-wrapper {
            margin-top: 1.4rem;
            padding-top: 1.15rem;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }

        .bar-track {
            width: 100%;
            height: 8px;
            background: rgba(255, 255, 255, 0.12);
            border-radius: 999px;
            overflow: hidden;
            display: flex;
        }

        .bar-principal {
            background: #94a3b8;
            height: 100%;
        }

        .bar-interest {
            background: #34d399;
            height: 100%;
        }

        .bar-legend {
            display: flex;
            justify-content: space-between;
            font-size: 0.78rem;
            color: #cbd5e1;
            margin-top: 0.55rem;
            font-variant-numeric: tabular-nums;
        }

        /* KPI Grid */
        .kpi-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1rem;
            margin-bottom: 1.5rem;
        }

        .kpi-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 18px;
            padding: 1.2rem 1.35rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
            transition: border-color 0.2s ease, transform 0.2s ease;
        }

        .kpi-card:hover {
            border-color: #cbd5e1;
            transform: translateY(-2px);
        }

        .kpi-label {
            font-size: 0.8rem;
            font-weight: 500;
            color: #64748b;
            margin-bottom: 0.45rem;
        }

        .kpi-value {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.45rem;
            font-weight: 800;
            color: #0f172a;
            font-variant-numeric: tabular-nums;
            overflow-wrap: anywhere;
        }

        .kpi-value.green {
            color: #059669;
        }

        /* Breakdown Card */
        .breakdown-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 18px;
            padding: 1.35rem 1.5rem;
            margin-bottom: 1rem;
        }

        .breakdown-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem 2rem;
        }

        .breakdown-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.55rem 0;
            border-bottom: 1px solid #f1f5f9;
            font-size: 0.9rem;
        }

        .breakdown-row:last-child {
            border-bottom: none;
        }

        .breakdown-key {
            color: #64748b;
        }

        .breakdown-val {
            font-weight: 600;
            color: #0f172a;
        }

        .footnote {
            color: #94a3b8;
            font-size: 0.78rem;
            line-height: 1.55;
        }

        /* Responsive adjustments */
        @media (max-width: 768px) {
            .plan-strip, .kpi-grid, .breakdown-grid {
                grid-template-columns: 1fr;
            }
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
        <div style="padding: 0.25rem 0 1.25rem 0; border-bottom: 1px solid #1e293b; margin-bottom: 1.25rem;">
            <div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:1.65rem;font-weight:800;letter-spacing:-0.05em;color:#ffffff;">
                <span style="color:#10b981;">◈</span> FINORA
            </div>
            <div style="color:#64748b;font-size:0.72rem;font-weight:600;letter-spacing:0.12em;margin-top:2px;">
                PERSONAL SAVINGS PLANNER
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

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
            format_func=lambda m: f"{m} months"
        )
        rate_pct = NCB_RATES[months]
        st.markdown(
            f"""
            <div style="background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.28);
                        border-radius:10px;padding:0.65rem 0.85rem;margin:0.5rem 0 0.85rem 0;
                        font-size:0.82rem;color:#a7f3d0;">
                NCB reference rate: <strong style="color:#ffffff;">{rate_pct:.2f}% p.a.</strong>
            </div>
            """,
            unsafe_allow_html=True
        )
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

    st.write("")
    calculate_clicked = st.button(
        "Calculate savings  →",
        type="primary",
        use_container_width=True
    )

    st.markdown(
        """
        <div class="footnote" style="margin-top:1.5rem;padding-top:1rem;border-top:1px solid #1e293b;">
            FINORA is an educational calculator. Estimates are not bank
            quotations or financial guarantees.
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# MAIN CONTENT
# ==========================================

st.markdown('<div class="brand-badge">◈ Smarter Saving Starts Here</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-title">Plan today. Grow tomorrow.</h1>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">Simulate your deposit growth with transparent simple and compound interest calculations.</div>',
    unsafe_allow_html=True
)

# Current Selection Strip
st.markdown('<div class="section-heading">Current configuration</div>', unsafe_allow_html=True)
st.markdown(
    f"""
    <div class="plan-strip">
        <div class="plan-item">
            <div class="plan-item-label">Initial Deposit</div>
            <div class="plan-item-value">{principal:,.2f}</div>
        </div>
        <div class="plan-item">
            <div class="plan-item-label">Annual Rate (p.a.)</div>
            <div class="plan-item-value accent">{rate_pct:.2f}%</div>
        </div>
        <div class="plan-item">
            <div class="plan-item-label">Duration</div>
            <div class="plan-item-value">{int(months)} month(s)</div>
        </div>
        <div class="plan-item">
            <div class="plan-item-label">Method</div>
            <div class="plan-item-value">{calculation_method}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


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

st.markdown('<div class="section-heading">Savings forecast</div>', unsafe_allow_html=True)

if result is None:
    st.markdown(
        """
        <div class="result-card">
            <div class="result-eyebrow">Ready to calculate</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif;font-size:1.55rem;
                        font-weight:700;margin:0.65rem 0 0.4rem 0;color:#ffffff;">
                Your projected balance will appear here.
            </div>
            <div class="result-sub">
                Configure your deposit details on the left and click
                <strong style="color:#6ee7b7;">Calculate savings</strong> to generate your forecast.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    growth_pct = (result["interest_earned"] / result["principal"] * 100.0) if result["principal"] > 0 else 0.0
    principal_share = (result["principal"] / result["final_amount"] * 100.0) if result["final_amount"] > 0 else 100.0
    interest_share = 100.0 - principal_share

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-top">
                <div class="result-eyebrow">Estimated final balance</div>
                <div class="growth-pill">+{growth_pct:.2f}% total return</div>
            </div>
            <div class="result-amount">{result["final_amount"]:,.2f}</div>
            <div class="result-sub">
                After <strong>{result["months"]} month(s)</strong> using {result["method"].lower()} at {result["rate_pct"]:.2f}% p.a.
            </div>
            <div class="bar-wrapper">
                <div class="bar-track">
                    <div class="bar-principal" style="width:{principal_share:.2f}%;"></div>
                    <div class="bar-interest" style="width:{interest_share:.2f}%;"></div>
                </div>
                <div class="bar-legend">
                    <span>● Principal ({principal_share:.1f}%)</span>
                    <span style="color:#6ee7b7;">● Interest ({interest_share:.1f}%)</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Initial Principal</div>
                <div class="kpi-value">{result["principal"]:,.2f}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Total Interest Earned</div>
                <div class="kpi-value green">+{result["interest_earned"]:,.2f}</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Effective Annual Rate</div>
                <div class="kpi-value">{result["rate_pct"]:.2f}%</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    bank_ref = "National Citizen Bank (NCB)" if result["rate_mode"] == "Bank-Based (NCB)" else "N/A — Custom Plan"

    st.markdown('<div class="section-heading">Calculation breakdown</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="breakdown-card">
            <div class="breakdown-grid">
                <div>
                    <div class="breakdown-row">
                        <span class="breakdown-key">Interest rate source</span>
                        <span class="breakdown-val">{result["rate_mode"]}</span>
                    </div>
                    <div class="breakdown-row">
                        <span class="breakdown-key">Calculation method</span>
                        <span class="breakdown-val">{result["method"]}</span>
                    </div>
                </div>
                <div>
                    <div class="breakdown-row">
                        <span class="breakdown-key">Savings duration</span>
                        <span class="breakdown-val">{result["months"]} month(s)</span>
                    </div>
                    <div class="breakdown-row">
                        <span class="breakdown-key">Bank reference</span>
                        <span class="breakdown-val">{bank_ref}</span>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.expander("How was this calculated?"):
        time_years = result["months"] / 12.0
        rate_decimal = result["rate_pct"] / 100.0

        st.write(f'**Principal (P):** {result["principal"]:,.2f}')
        st.write(f'**Annual rate (r):** {rate_decimal:.6f}')
        st.write(f'**Time (t):** {result["months"]} / 12 = {time_years:.4f} year(s)')

        if result["method"] == "Simple Interest":
            st.latex(r"A = P(1 + rt)")
            st.caption("Interest is calculated only on the original principal.")
        else:
            st.latex(r"A = P(1 + r)^t")
            st.caption(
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
