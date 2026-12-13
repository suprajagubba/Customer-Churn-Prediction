A Machine Learning-based web application that predicts whether a telecom customer is likely to leave a service provider.



This project uses customer information and service details to predict customer churn. It also provides churn probability, retention probability, customer risk assessment, and retention recommendations.



- Customer churn prediction using Machine Learning
- Customer probability analysis
- Low, Medium, and High risk assessment
- Personalized customer retention recommendations
- Interactive business insights dashboard
- Customer churn data visualizations
- Downloadable CSV prediction reports



- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn
- Joblib

The application uses a trained Random Forest classification model with preprocessing integrated into a Scikit-learn Pipeline.



Telco Customer Churn dataset containing 7,043 customer records and 21 columns.



1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Customer-Churn-Prediction
   ```

3. Create a virtual environment:

   ```bash
   python -m venv churn_env
   ```

4. Activate the environment on Windows:

   ```bash
   churn_env\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python -m streamlit run app.py
   ```


```text
Customer-Churn-Prediction/
│
├── app.py
├── eda.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── Telco-Customer-Churn.csv
│   └── Telco-Customer-Churn-Cleaned.csv
│
├── models/
│   └── customer_churn_model.pkl
│
├── notebooks/
│
├── reports/
│   └── eda/
│
└── app_backup.py
```


The tuned Random Forest model achieved approximately:

- Accuracy: 75.09%
- Churn Precision: 52%
- Churn Recall: 79%
- Churn F1-score: 63%

These results are based on the project's validation split.


- Deploy the application to Streamlit Community Cloud.
- Add customer-level historical data.
- Improve model performance through experimentation.
- Add model monitoring and explainability.

Developed as a Machine Learning and Data Science project.

![Business Overview](../screenshots/business-overview.png)

![Customer Churn Analysis](../screenshots/customer-churn-analysis-1.png)

![Churn Analysis](../screenshots/customer-churn-analysis-2.png)


![Customer Tenure Analysis](../screenshots/customer-tenure-analysis.png)

![Feature Importance](../screenshots/feature-importance.png)

![Prediction Input Form](../screenshots/prediction-input-form.png)

![Prediction Result](../screenshots/prediction-result.png)
