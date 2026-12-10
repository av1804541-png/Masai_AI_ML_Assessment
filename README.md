# Masai AI/ML Assessment Project

## Project Overview
This project analyzes food delivery orders and customer support tickets to perform customer segmentation and refund-risk prediction.

## Project Structure

- data/raw: Original datasets
- data/processed: Cleaned and feature-engineered datasets
- src: Python source code
- docs: Project documentation
- models: Trained machine learning models

## Part A: Data Cleaning and Feature Engineering

- Data quality audit
- Missing value handling
- Duplicate removal
- Outlier analysis
- Feature engineering
- One-hot encoding
- Membership ordinal encoding

### Output Files
- orders_clean.csv
- orders_features.csv
- docs/data_audit.md

## Part B: Machine Learning

### Customer Segmentation
- Customer-level aggregation
- K-Means clustering (K=2 to K=6)
- Silhouette score evaluation
- Selected K=3

### Refund-Risk Prediction
- Baseline model
- Logistic Regression
- Random Forest
- XGBoost
- GridSearchCV
- RandomizedSearchCV
- L1 and L2 regularization
- Threshold and cost analysis

### Fairness Analysis
- Metro vs Tier-2 comparison
- Precision, Recall, F1-score
- False Positive Rate
- False Negative Rate

### Model Deployment Preparation
- Model versioning
- Model metadata
- Prediction function

## Technologies
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Google Colab

## How to Run
Run the notebook cells in sequence after uploading the raw datasets.
