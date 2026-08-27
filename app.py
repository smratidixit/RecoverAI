import streamlit as st
import pandas as pd
import joblib

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="RecoverAI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "transactions" not in st.session_state:
    st.session_state.transactions = []

# =========================================================
# LOGIN PAGE
# =========================================================

if not st.session_state.logged_in:

    st.markdown(
        """
        <div style="text-align:center; padding-top:80px;">
            <h1>🤖 RecoverAI</h1>
            <p style="font-size:20px;">
                AI-Powered Payment Failure Recovery Platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.subheader("🔐 Login")

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.button(
            "🚀 Login",
            use_container_width=True
        )

        if login_button:

            if username == "admin" and password == "recoverai123":

                st.session_state.logged_in = True

                st.success(
                    "Login successful! Welcome to RecoverAI."
                )

                st.rerun()

            else:

                st.error(
                    "❌ Invalid username or password."
                )

        st.caption(
            "Demo credentials: admin / recoverai123"
        )

    st.stop()

# =========================================================
# LOAD MODEL
# =========================================================

try:
    model = joblib.load("recovery_model.pkl")
except Exception:
    model = None

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 0px;
    }

    .subtitle {
        font-size: 18px;
        color: #777777;
        margin-bottom: 25px;
    }

    .section-title {
        font-size: 25px;
        font-weight: 600;
        margin-top: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🤖 RecoverAI")

st.sidebar.success(
    "🟢 Logged in as admin"
)

if st.sidebar.button(
    "🚪 Logout",
    use_container_width=True
):

    st.session_state.logged_in = False

    st.rerun()

st.sidebar.divider()

st.sidebar.title(
    "⚙️ Payment Analysis"
)

customer_name = st.sidebar.text_input(
    "Customer Name",
    value="Rahul"
)

amount = st.sidebar.number_input(
    "Payment Amount (₹)",
    min_value=1,
    value=2499
)

payment_method = st.sidebar.selectbox(
    "Payment Method",
    [
        "CARD",
        "UPI",
        "NET_BANKING",
        "WALLET"
    ]
)

failure_reason = st.sidebar.selectbox(
    "Failure Reason",
    [
        "NETWORK_ERROR",
        "INSUFFICIENT_FUNDS",
        "BANK_DECLINED",
        "TIMEOUT",
        "TECHNICAL_ERROR"
    ]
)

attempt_number = st.sidebar.number_input(
    "Attempt Number",
    min_value=1,
    max_value=10,
    value=1
)

customer_age = st.sidebar.number_input(
    "Customer Age",
    min_value=18,
    max_value=100,
    value=21
)

previous_success_rate = st.sidebar.slider(
    "Previous Success Rate",
    min_value=0.0,
    max_value=1.0,
    value=0.90,
    step=0.01
)

time_of_day = st.sidebar.slider(
    "Time of Day",
    min_value=0,
    max_value=23,
    value=20
)

device = st.sidebar.selectbox(
    "Device",
    [
        "Android",
        "iOS",
        "Web"
    ]
)

st.sidebar.divider()

analyze = st.sidebar.button(
    "🚀 Analyze Payment",
    use_container_width=True
)

# =========================================================
# MAIN HEADER
# =========================================================

st.markdown(
    '<div class="main-title">🤖 RecoverAI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Payment Failure Recovery Platform</div>',
    unsafe_allow_html=True
)

st.write(
    "Recover failed payments intelligently using machine learning, "
    "recovery analytics and personalized customer communication."
)

st.divider()

# =========================================================
# RECOVERY OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-title">📊 Recovery Overview</div>',
    unsafe_allow_html=True
)

if len(st.session_state.transactions) > 0:

    history_df = pd.DataFrame(
        st.session_state.transactions
    )

    total_transactions = len(
        history_df
    )

    total_failed_amount = history_df[
        "Amount"
    ].sum()

    average_probability = history_df[
        "Recovery Probability"
    ].mean()

    total_potential_recovery = history_df[
        "Potential Recovery"
    ].sum()

else:

    total_transactions = 0
    total_failed_amount = 0
    average_probability = 0
    total_potential_recovery = 0

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Transactions Analyzed",
        total_transactions
    )

with col2:
    st.metric(
        "Failed Payment Value",
        f"₹{total_failed_amount:,.0f}"
    )

with col3:
    st.metric(
        "Average Recovery",
        f"{average_probability:.1f}%"
    )

with col4:
    st.metric(
        "Potential Recovery",
        f"₹{total_potential_recovery:,.0f}"
    )

st.divider()

# =========================================================
# CURRENT PAYMENT
# =========================================================

st.markdown(
    '<div class="section-title">💳 Current Payment</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Customer",
        customer_name
    )

with col2:
    st.metric(
        "Amount",
        f"₹{amount}"
    )

with col3:
    st.metric(
        "Payment Method",
        payment_method
    )

with col4:
    st.metric(
        "Failure",
        failure_reason
    )

# =========================================================
# ANALYZE PAYMENT
# =========================================================

if analyze:

    input_data = pd.DataFrame({
        "amount": [amount],
        "payment_method": [payment_method],
        "failure_reason": [failure_reason],
        "attempt_number": [attempt_number],
        "customer_age": [customer_age],
        "previous_success_rate": [previous_success_rate],
        "time_of_day": [time_of_day],
        "device": [device]
    })

    # =====================================================
    # MODEL PREDICTION
    # =====================================================

    if model is not None:

        try:

            probability = model.predict_proba(
                input_data
            )[0][1]

        except Exception:

            try:

                prediction = model.predict(
                    input_data
                )[0]

                probability = float(
                    prediction
                )

            except Exception:

                probability = 0.75

    else:

        probability = 0.75

    probability = max(
        0,
        min(1, probability)
    )

    probability_percent = probability * 100

    # =====================================================
    # RECOVERY ACTION
    # =====================================================

    if probability >= 0.80:

        recovery_action = "Retry Payment"

        customer_message = (
            f"Hi {customer_name}! Your payment of ₹{amount} "
            "could not be completed because of a temporary issue. "
            "Please try the payment again."
        )

    elif probability >= 0.60:

        recovery_action = "Send Payment Reminder"

        customer_message = (
            f"Hi {customer_name}! We noticed that your payment "
            f"of ₹{amount} was unsuccessful. Please try completing "
            "your payment again when convenient."
        )

    elif probability >= 0.40:

        recovery_action = "Offer Alternative Payment Method"

        customer_message = (
            f"Hi {customer_name}! Your payment of ₹{amount} "
            "was unsuccessful. Please try another payment method "
            "such as UPI or a different card."
        )

    else:

        recovery_action = "Contact Customer Support"

        customer_message = (
            f"Hi {customer_name}! We were unable to process your "
            f"payment of ₹{amount}. Please contact our support team "
            "for assistance."
        )

    # =====================================================
    # STATUS
    # =====================================================

    if probability >= 0.70:

        status = "High Potential"

    elif probability >= 0.40:

        status = "Medium Potential"

    else:

        status = "Low Potential"

    # =====================================================
    # RISK
    # =====================================================

    if probability >= 0.70:

        risk = "Low Risk"

    elif probability >= 0.40:

        risk = "Medium Risk"

    else:

        risk = "High Risk"

    # =====================================================
    # POTENTIAL RECOVERY
    # =====================================================

    potential_recovered = (
        amount * probability
    )

    # =====================================================
    # RECOVERY STRATEGY
    # =====================================================

    if (
        failure_reason == "NETWORK_ERROR"
        and probability >= 0.70
    ):

        recovery_strategy = "🔄 Retry Immediately"

        strategy_description = (
            "The failure appears temporary and the customer has "
            "a strong probability of successful recovery. "
            "A quick retry is recommended."
        )

    elif failure_reason == "BANK_DECLINED":

        recovery_strategy = (
            "💳 Suggest Alternative Payment"
        )

        strategy_description = (
            "The bank declined the transaction. Encourage the "
            "customer to use another card, UPI or payment method."
        )

    elif failure_reason == "INSUFFICIENT_FUNDS":

        recovery_strategy = (
            "📩 Send Payment Reminder"
        )

        strategy_description = (
            "The customer may need to add funds before retrying. "
            "A reminder can encourage them to complete the payment later."
        )

    elif attempt_number >= 3:

        recovery_strategy = (
            "👩‍💻 Contact Customer Support"
        )

        strategy_description = (
            "Multiple payment attempts have failed. Direct support "
            "can help identify and resolve the underlying problem."
        )

    elif probability >= 0.60:

        recovery_strategy = (
            "📩 Send Personalized Reminder"
        )

        strategy_description = (
            "The payment has reasonable recovery potential. "
            "A personalized reminder can encourage another attempt."
        )

    elif probability >= 0.40:

        recovery_strategy = (
            "💳 Offer Alternative Payment"
        )

        strategy_description = (
            "Recovery probability is moderate. Offering another "
            "payment method may improve the chance of success."
        )

    else:

        recovery_strategy = (
            "🎯 Targeted Recovery"
        )

        strategy_description = (
            "Recovery probability is relatively low. A targeted "
            "customer-support approach is recommended instead of "
            "repeated retries."
        )

    # =====================================================
    # SAVE TRANSACTION
    # =====================================================

    transaction = {
        "Customer": customer_name,
        "Amount": amount,
        "Payment Method": payment_method,
        "Failure Reason": failure_reason,
        "Attempt": attempt_number,
        "Recovery Probability": round(
            probability_percent,
            2
        ),
        "Recommended Action": recovery_action,
        "Recovery Strategy": recovery_strategy,
        "Potential Recovery": round(
            potential_recovered,
            2
        ),
        "Status": status
    }

    st.session_state.transactions.append(
        transaction
    )

    # =====================================================
    # AI RESULT
    # =====================================================

    st.divider()

    st.markdown(
        '<div class="section-title">🧠 AI Recovery Decision</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Recovery Probability",
            f"{probability_percent:.1f}%"
        )

    with col2:
        st.metric(
            "Recommended Action",
            recovery_action
        )

    with col3:
        st.metric(
            "Recovery Status",
            status
        )

    # =====================================================
    # RECOVERY STRATEGY
    # =====================================================

    st.subheader(
        "🎯 Recovery Strategy"
    )

    st.success(
        f"**{recovery_strategy}**\n\n"
        f"{strategy_description}"
    )

    # =====================================================
    # PROBABILITY
    # =====================================================

    st.subheader(
        "🎯 Recovery Probability"
    )

    st.progress(
        probability
    )

    st.write(
        f"Estimated probability of recovering this payment: "
        f"**{probability_percent:.1f}%**"
    )

    # =====================================================
    # PAYMENT ANALYTICS
    # =====================================================

    st.subheader(
        "📈 Payment Analytics"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Failed Amount",
            f"₹{amount:,.0f}"
        )

    with col2:
        st.metric(
            "Potential Recovery",
            f"₹{potential_recovered:,.0f}"
        )

    with col3:
        st.metric(
            "Recovery Risk",
            risk
        )

    with col4:
        st.metric(
            "Attempt Number",
            attempt_number
        )

    # =====================================================
    # RECOVERY CHART
    # =====================================================

    st.subheader(
        "📊 Recovery Potential"
    )

    chart_data = pd.DataFrame(
        {
            "Category": [
                "Recovery Potential",
                "Unrecovered Risk"
            ],
            "Percentage": [
                probability_percent,
                100 - probability_percent
            ]
        }
    )

    st.bar_chart(
        chart_data.set_index(
            "Category"
        )
    )

    # =====================================================
    # RECOMMENDED ACTION
    # =====================================================

    st.subheader(
        "💡 Recommended Recovery Action"
    )

    st.info(
        f"**{recovery_action}**\n\n"
        "This recommendation is based on the transaction "
        "characteristics and predicted recovery probability."
    )

    # =====================================================
    # CUSTOMER MESSAGE
    # =====================================================

    st.subheader(
        "📩 Customer Recovery Message"
    )

    st.success(
        customer_message
    )

    # =====================================================
    # AI EXPLANATION
    # =====================================================

    st.subheader(
        "🔍 Why RecoverAI Made This Decision"
    )

    reasons = []

    if previous_success_rate >= 0.80:

        reasons.append(
            "The customer has a strong previous payment success rate."
        )

    elif previous_success_rate < 0.50:

        reasons.append(
            "The customer's previous payment success rate is relatively low."
        )

    else:

        reasons.append(
            "The customer's previous payment history shows a moderate success rate."
        )

    if failure_reason == "NETWORK_ERROR":

        reasons.append(
            "The failure is network-related and may be temporary."
        )

    elif failure_reason == "INSUFFICIENT_FUNDS":

        reasons.append(
            "Insufficient funds make an immediate retry less likely to succeed."
        )

    elif failure_reason == "BANK_DECLINED":

        reasons.append(
            "The bank declined the transaction, making an alternative payment method useful."
        )

    elif failure_reason == "TIMEOUT":

        reasons.append(
            "The transaction timed out, so another attempt may succeed."
        )

    elif failure_reason == "TECHNICAL_ERROR":

        reasons.append(
            "A technical error may be temporary and could be resolved by retrying."
        )

    if attempt_number == 1:

        reasons.append(
            "This is the first attempt, so recovery potential is relatively strong."
        )

    elif attempt_number >= 3:

        reasons.append(
            "Multiple failed attempts suggest that repeated retries may be less effective."
        )

    else:

        reasons.append(
            "The customer has already made a previous attempt."
        )

    for reason in reasons:

        st.write(
            "• " + reason
        )

    # =====================================================
    # CURRENT TRANSACTION DATA
    # =====================================================

    with st.expander(
        "🔍 View Current Transaction Data"
    ):

        st.dataframe(
            input_data,
            use_container_width=True,
            hide_index=True
        )

# =========================================================
# TRANSACTION HISTORY
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">📋 Transaction History</div>',
    unsafe_allow_html=True
)

if len(st.session_state.transactions) > 0:

    history_df = pd.DataFrame(
        st.session_state.transactions
    )

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # HISTORY CHART
    # -----------------------------------------------------

    st.subheader(
        "📊 Recovery Probability by Transaction"
    )

    history_chart = history_df[
        [
            "Customer",
            "Recovery Probability"
        ]
    ].copy()

    history_chart = history_chart.set_index(
        "Customer"
    )

    st.bar_chart(
        history_chart
    )

    # -----------------------------------------------------
    # CSV DOWNLOAD
    # -----------------------------------------------------

    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Transaction History",
        data=csv_data,
        file_name="recoverai_transaction_history.csv",
        mime="text/csv",
        use_container_width=True
    )

    # -----------------------------------------------------
    # CLEAR HISTORY
    # -----------------------------------------------------

    if st.button(
        "🗑️ Clear Transaction History",
        use_container_width=True
    ):

        st.session_state.transactions = []

        st.rerun()

else:

    st.info(
        "No transactions analyzed yet. "
        "Analyze a payment to create transaction history."
    )

# =========================================================
# ABOUT RECOVERAI
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">💡 About RecoverAI</div>',
    unsafe_allow_html=True
)

st.write(
    """
    **RecoverAI** is an AI-powered payment recovery platform designed
    to help businesses recover failed transactions intelligently.

    Instead of treating every failed payment in the same way, RecoverAI
    analyzes transaction and customer information to estimate the
    likelihood of successful recovery and recommend an appropriate
    recovery strategy.
    """
)

# =========================================================
# HOW IT WORKS
# =========================================================

st.markdown(
    '<div class="section-title">⚙️ How RecoverAI Works</div>',
    unsafe_allow_html=True
)

step1, step2, step3, step4, step5 = st.columns(5)

with step1:

    st.info(
        "💳 **1. Payment Failure**\n\n"
        "A payment fails because of a network, bank, "
        "funds or technical issue."
    )

with step2:

    st.info(
        "📊 **2. Data Analysis**\n\n"
        "RecoverAI examines transaction and customer "
        "features."
    )

with step3:

    st.info(
        "🧠 **3. ML Prediction**\n\n"
        "The machine-learning model predicts recovery probability."
    )

with step4:

    st.info(
        "🎯 **4. Strategy**\n\n"
        "The system selects the most suitable recovery action."
    )

with step5:

    st.info(
        "📩 **5. Recovery Message**\n\n"
        "A personalized message is generated for the customer."
    )

# =========================================================
# TECHNOLOGY STACK
# =========================================================

st.markdown(
    '<div class="section-title">🛠️ Technology Stack</div>',
    unsafe_allow_html=True
)

tech_col1, tech_col2, tech_col3, tech_col4 = st.columns(4)

with tech_col1:

    st.write(
        "🐍 **Python**"
    )

with tech_col2:

    st.write(
        "🤖 **Machine Learning**"
    )

with tech_col3:

    st.write(
        "📊 **Pandas**"
    )

with tech_col4:

    st.write(
        "🌐 **Streamlit**"
    )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "RecoverAI | AI-Powered Payment Recovery Platform"
)