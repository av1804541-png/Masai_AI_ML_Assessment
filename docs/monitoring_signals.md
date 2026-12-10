
# Model Monitoring Signals

## 1. Prediction Monitoring
- Track the percentage of high-risk and low-risk predictions.
- Monitor changes in refund-risk probability distribution.
- Alert if prediction distribution changes significantly.

## 2. Data Quality Monitoring
- Check missing values in incoming features.
- Detect invalid or unexpected feature values.
- Monitor changes in feature distributions.

## 3. Model Performance Monitoring
- Track accuracy, precision, recall, F1-score and ROC-AUC.
- Compare predicted refund risk with actual refund outcomes.
- Monitor false positives and false negatives.

## 4. Fairness Monitoring
- Compare precision, recall and false positive rates across city tiers.
- Investigate differences between Metro and Tier-2 customers.
- Review fairness metrics periodically.

## 5. Operational Monitoring
- Monitor API response time and error rate.
- Track API availability.
- Record prediction failures and invalid requests.
