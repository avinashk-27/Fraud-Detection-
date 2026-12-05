<h1>Overview</h1>

Fraud is extremely rare compared to legitimate transactions, so a model can reach very high accuracy while catching almost no fraud. This project:

Explores transaction patterns to understand where and how fraud occurs
Engineers balance-based features
Trains a Logistic Regression classifier using class_weight="balanced" to handle the imbalance
Evaluates with precision, recall, and F1-score and a confusion matrix, not accuracy alone
Saves the full preprocessing + model pipeline for reuse


Workflow
1. Data Inspection
Loaded the dataset and checked shape, data types, and missing values
Checked the class distribution of isFraud and isFlaggedFraud

3. Exploratory Data Analysis
Transaction type distribution (bar chart)
Fraud rate by transaction type to find which types are riskiest
Amount distribution on a log scale, plus amount vs. fraud boxplot
Fraud over time using step
Top senders, top receivers, and accounts with the most fraud
Fraud counts for TRANSFER and CASH_OUT transactions
Correlation heatmap of amount and balance columns
Identified transactions where the sender's balance is fully drained (oldbalanceOrg > 0 and newbalanceOrig == 0) in TRANSFER / CASH_OUT, a common fraud pattern

5. Feature Engineering
balanceDiffOrig = oldbalanceOrg - newbalanceOrig
balanceDiffDest = newbalanceDest - oldbalanceDest
Dropped step, nameOrig, nameDest, and isFlaggedFraud before modeling
6. Preprocessing
Numerical features (amount, oldbalanceOrg, newbalanceOrig, oldbalanceDest, newbalanceDest) scaled with StandardScaler
Categorical feature (type) encoded with OneHotEncoder
Both wrapped in a ColumnTransformer
7. Train / Test Split
70% train / 30% test, stratified on isFraud to preserve the fraud ratio


Results

Evaluation uses:

                  precision    recall  f1-score   support

           0       1.00      0.95      0.97   1906322
           1       0.02      0.93      0.04      2464
