import streamlit as st
import pandas as pd
import joblib

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# LOAD MODEL AND DATASET
# ==========================================

@st.cache_resource
def load_model():
    return joblib.load("models/customer_churn_model.pkl")


@st.cache_data
def load_dataset():
    return pd.read_csv("data/Telco-Customer-Churn.csv")


model = load_model()
df = load_dataset()

# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("📊 Customer Churn Prediction System")

st.write(
    "Predict whether a customer is likely to leave "
    "the telecom service using Machine Learning."
)

st.divider()


# ==========================================
# CUSTOMER INFORMATION
# ==========================================

st.header("👤 Enter Customer Details")

col1, col2, col3 = st.columns(3)

with col1:

    gender = st.selectbox(
        "Gender", ["Female", "Male"]
    )

    senior = st.selectbox(
        "Senior Citizen", [0, 1]
    )

    partner = st.selectbox(
        "Partner", ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents", ["Yes", "No"]
    )

    tenure = st.slider(
        "Tenure (Months)", 0, 72, 12
    )

    phone = st.selectbox(
        "Phone Service", ["Yes", "No"]
    )

    # Dependent Multiple Lines options
    if phone == "No":
        multiple_options = ["No phone service"]
    else:
        multiple_options = ["Yes", "No"]

    multiple = st.selectbox(
    "Multiple Lines",
    ["Yes", "No", "No phone service"]
    )
    

with col2:

    internet = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    internet_options = ["Yes", "No", "No internet service"]

    security = st.selectbox(
        "Online Security",
        internet_options
    )

    backup = st.selectbox(
        "Online Backup",
        internet_options
    )

    protection = st.selectbox(
        "Device Protection",
        internet_options
    )

    tech = st.selectbox(
        "Tech Support",
        internet_options
    )

    tv = st.selectbox(
        "Streaming TV",
        internet_options
    )

    movies = st.selectbox(
        "Streaming Movies",
        internet_options
    )


with col3:

    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    paperless = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )

    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    monthly = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        max_value=200.0,
        value=70.0,
        step=1.0
    )

    total = st.number_input(
        "Total Charges",
        min_value=0.0,
        max_value=10000.0,
        value=840.0,
        step=10.0,
        format="%.2f",
        help="Enter the customer's actual accumulated charges."
    )

st.divider()


# ==========================================
# TOTAL CHARGES INPUT
# ==========================================

total = st.number_input(
    "Total Charges",
    min_value=0.0,
    max_value=10000.0,
    value=840.0,
    step=10.0,
    format="%.2f",
    help="Enter the customer's actual accumulated charges."
)
st.divider()

# ==========================================
# CUSTOMER CHURN PREDICTION
# ==========================================

if st.button(
    "🔍 Predict Customer Churn",
    type="primary",
    width="stretch"
):

  
    # ======================================
    # CUSTOMER INPUT VALIDATION
    # ======================================

    errors = []

    internet_fields = {
        "Online Security": security,
        "Online Backup": backup,
        "Device Protection": protection,
        "Tech Support": tech,
        "Streaming TV": tv,
        "Streaming Movies": movies
    }

    if internet == "No":
        for field, value in internet_fields.items():
            if value != "No internet service":
                errors.append(
                    f"{field} must be 'No internet service' "
                    "when Internet Service is No."
                )
    else:
        for field, value in internet_fields.items():
            if value == "No internet service":
                errors.append(
                    f"{field} cannot be 'No internet service' "
                    "when Internet Service is available."
                )

    if phone == "No" and multiple != "No phone service":
        errors.append(
            "Multiple Lines must be 'No phone service' "
            "when Phone Service is No."
        )

    if phone == "Yes" and multiple == "No phone service":
        errors.append(
            "Multiple Lines cannot be 'No phone service' "
            "when Phone Service is Yes."
        )

    if errors:
        st.error("Please correct the following customer details:")

        for error in errors:
            st.warning(error)

    else:

        customer = pd.DataFrame([{

            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone,
            "MultipleLines": multiple,
            "InternetService": internet,
            "OnlineSecurity": security,
            "OnlineBackup": backup,
            "DeviceProtection": protection,
            "TechSupport": tech,
            "StreamingTV": tv,
            "StreamingMovies": movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly,
            "TotalCharges": total

        }])

        # Generate prediction

        prediction = model.predict(customer)[0]

        probability = model.predict_proba(customer)[0]

        churn_index = list(model.classes_).index("Yes")

        churn_probability = probability[churn_index] * 100

        # ======================================
        # CHURN PROBABILITY
        # ======================================

        retention_probability = 100 - churn_probability

        st.subheader("Customer Probability Analysis")

        prob_col1, prob_col2 = st.columns(2)

        with prob_col1:
            st.metric(
                "Churn Probability",
                f"{churn_probability:.2f}%"
            )

        with prob_col2:
            st.metric(
                "Retention Probability",
                f"{retention_probability:.2f}%"
            )

        st.progress(float(churn_probability / 100))

        # ======================================
        # CUSTOMER RISK ASSESSMENT
        # ======================================

        st.subheader("🚦 Customer Risk Assessment")

        if churn_probability < 30:

            risk_level = "Low Risk"

            risk_message = (
                "Customer is likely to stay."
            )

        elif churn_probability < 60:

            risk_level = "Medium Risk"

            risk_message = (
                "Customer may need attention."
            )

        else:

            risk_level = "High Risk"

            risk_message = (
                "Customer has a high chance of leaving."
            )

        st.write("Risk Level:", risk_level)

        st.info(risk_message)

        # ======================================
        # RETENTION RECOMMENDATION
        # ======================================

        st.subheader("💡 Recommended Action")

        if churn_probability >= 60:

            st.warning(
                "Offer personalized discounts, improve "
                "customer support, and consider a "
                "long-term contract."
            )

        elif churn_probability >= 30:

            st.info(
                "Monitor customer satisfaction and provide "
                "suitable offers to improve retention."
            )

        else:
            st.success(
                "Maintain good customer service and continue "
                "providing a positive customer experience."
            )
            
        # DOWNLOAD CUSTOMER PREDICTION REPORT
        st.divider()
        st.subheader("📥 Download Prediction Report")

        report = customer.copy()
        report["Predicted Churn"] = prediction
        report["Churn Probability (%)"] = round(churn_probability, 2)
        report["Retention Probability (%)"] = round(retention_probability, 2)
        report["Risk Level"] = risk_level

        csv_report = report.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download CSV Report",
            data=csv_report,
            file_name="customer_churn_prediction_report.csv",
            mime="text/csv",
            use_container_width=True
        )



# ==========================================
# PROJECT FOOTER
# ==========================================

st.divider()

st.caption(
    "Customer Churn Prediction | Machine Learning Project"
)

# ==========================================
# BUSINESS INSIGHTS & EDA DASHBOARD
# ==========================================

st.divider()

st.title("📊 Business Insights & Data Analysis")

st.write(
    "Explore customer churn patterns and understand "
    "the key factors influencing customer retention."
)

# ==========================================
# BUSINESS KPI CALCULATIONS
# ==========================================

st.header("📌 Business Overview")

total_customers = len(df)

churned_customers = (
    df["Churn"].astype(str).str.strip() == "Yes"
).sum()

retained_customers = (
    total_customers - churned_customers
)

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers > 0 else 0
)

# ==========================================
# DISPLAY KPI CARDS
# ==========================================

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:

    st.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

with kpi2:

    st.metric(
        "Churned Customers",
        f"{churned_customers:,}"
    )

with kpi3:

    st.metric(
        "Retained Customers",
        f"{retained_customers:,}"
    )

with kpi4:

    st.metric(
        "Churn Rate",
        f"{churn_rate:.2f}%"
    )

st.divider()

# ==========================================
# CUSTOMER CHURN ANALYSIS
# ==========================================

st.header("📈 Customer Churn Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Customer Churn Distribution")

    st.image(
        "reports/eda/churn_distribution.png",
        width="stretch"
    )

with col2:

    st.subheader("Churn by Contract Type")

    st.image(
        "reports/eda/churn_by_contract.png",
        width="stretch"
    )

# ==========================================
# INTERNET SERVICE & MONTHLY CHARGES
# ==========================================

col3, col4 = st.columns(2)

with col3:

    st.subheader("Churn by Internet Service")

    st.image(
        "reports/eda/churn_by_internet_service.png",
        width="stretch"
    )

with col4:

    st.subheader("Monthly Charges Analysis")

    st.image(
        "reports/eda/churn_by_monthly_charges.png",
        width="stretch"
    )

# ==========================================
# CUSTOMER TENURE ANALYSIS
# ==========================================

st.divider()

st.subheader("Customer Tenure Analysis")

st.image(
    "reports/eda/churn_by_tenure.png",
    width="stretch"
)

# ==========================================
# FEATURE IMPORTANCE ANALYSIS
# ==========================================

st.divider()

st.header("🎯 Customer Churn Factor Analysis")

st.write(
    "Identify the most influential factors "
    "affecting customer churn predictions."
)

st.subheader("Top 15 Customer Churn Factors")

st.image(
    "reports/eda/feature_importance.png",
    width="stretch"
)

# ==========================================
# DASHBOARD FOOTER
# ==========================================

st.divider()

st.success(
    "EDA Dashboard loaded successfully!"
)

st.caption(
    "Developed using Python, Streamlit, "
    "Pandas and Random Forest."
)

