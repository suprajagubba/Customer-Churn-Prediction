# Customer Churn Prediction System

A Machine Learning-based web application that predicts whether a telecom customer is likely to leave their service provider.

**Live Application:** [Try Customer Churn Prediction](https://customer-churn-prediction-vvryntzvpjzbmwqqmdspac.streamlit.app/)

**GitHub Repository:** [Customer-Churn-Prediction](https://github.com/suprajagubba/Customer-Churn-Prediction)

---

## Project Overview

Customer churn is a major challenge for telecommunications companies. Identifying customers who are likely to leave helps businesses take proactive steps to improve customer retention.

This project uses customer demographic information, account details, and service usage information to predict customer churn using Machine Learning.

The application provides churn probability, retention probability, customer risk assessment, and recommended retention actions through an interactive Streamlit dashboard.

## Key Features

- Customer churn prediction using Machine Learning.
- Churn and retention probability analysis.
- Low, Medium, and High customer risk assessment.
- Customer retention recommendations.
- Interactive business insights dashboard.
- Exploratory Data Analysis (EDA) visualizations.
- Feature importance analysis.
- Downloadable CSV prediction reports.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model | Random Forest Classifier |
| Web Framework | Streamlit |
| Data Visualization | Matplotlib, Seaborn |
| Model Persistence | Joblib |

## Dataset

The project uses the **Telco Customer Churn Dataset**, containing:

- 7,043 customer records.
- 21 columns.
- Customer demographic information.
- Account and billing details.
- Telecom service information.
- Customer churn status.

## Machine Learning Model

A tuned Random Forest classification model is used to predict customer churn.

The preprocessing steps are integrated into a Scikit-learn Pipeline, which includes feature scaling and categorical encoding.

### Model Performance

The tuned Random Forest model achieved the following results on the project's validation split:

| Metric | Score |
|---|---:|
| Accuracy | 75.09% |
| Churn Precision | 52% |
| Churn Recall | 79% |
| Churn F1-score | 63% |

The model emphasizes identifying customers who are likely to churn, making recall an important evaluation metric.

## Application Screenshots

### Business Overview
![Business Overview](screenshots/business-overview.png)

### Customer Churn Analysis
![Customer Churn Analysis](screenshots/customer-churn-analysis-1.png)

### Churn Analysis
![Churn Analysis](screenshots/customer-churn-analysis-2.png)

### Customer Tenure Analysis
![Customer Tenure Analysis](screenshots/customer-tenure-analysis.png)

### Feature Importance
![Feature Importance](screenshots/feature-importance.png)

### Prediction Input Form
![Prediction Input Form](screenshots/prediction-input-form.png)

### Prediction Result
![Prediction Result](screenshots/prediction-result.png)

## Project Structure

```text
Customer-Churn-Prediction/
│
├── app.py
├── eda.py
├── requirements.txt
├── runtime.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── Telco-Customer-Churn.csv
│   └── Telco-Customer-Churn-Cleaned.csv
│
├── models/
│   └── customer_churn_model.pkl
│
├── notebooks/
│   └── Customer_Churn_Analysis
│
├── reports/
│   └── eda/
│
└── screenshots/
    ├── business-overview.png
    ├── customer-churn-analysis-1.png
    ├── customer-churn-analysis-2.png
    ├── customer-tenure-analysis.png
    ├── feature-importance.png
    ├── prediction-input-form.png
    └── prediction-result.png
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/suprajagubba/Customer-Churn-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd Customer-Churn-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv churn_env
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\churn_env\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Future Enhancements

- Experiment with additional Machine Learning algorithms.
- Improve prediction performance through feature engineering and model tuning.
- Integrate historical customer data.
- Add model monitoring and explainability.
- Enhance customer retention recommendations.

## Author

Developed as a Machine Learning and Data Science project.
