
# Model Card: Refund Risk Prediction

## 1. Model Overview
- Model name: Random Forest Classifier
- Version: 1.0
- Task: Binary classification
- Target: refund_requested
- Prediction threshold: 0.50
- Input features: 36

## 2. Intended Use
The model predicts the probability of a customer order requesting a refund.

It can support:
- Customer support prioritization.
- Identification of potentially high-risk orders.
- Human review of high-risk cases.

The model should support decisions, not automatically reject customer refunds.

## 3. Training Data
- Dataset: Cleaned order data.
- Total orders: 4,000
- Training split: 80% (3,200 records)
- Testing split: 20% (800 records)
- Random state: 42
- Split strategy: Stratified.

## 4. Model Performance
- Accuracy: 0.85
- Precision (refund class): 0.35
- Recall (refund class): 0.44
- F1-score (refund class): 0.39
- ROC-AUC: 0.7790

## 5. Decision Threshold
The selected threshold is 0.50.

The threshold was selected using a cost comparison:
- False Positive cost: 100
- False Negative cost: 500
- Estimated cost at threshold 0.50: 30,800

## 6. Important Features
Top features based on Random Forest importance:
1. delay_min
2. delay_ratio
3. actual_delivery_min
4. restaurant_rating
5. delivery_distance_km
6. value_per_item
7. order_value_inr
8. avg_order_value_inr
9. customer_tenure_days
10. promised_eta_min

## 7. Fairness Evaluation
Evaluation by city tier:

Metro:
- Precision: 0.373
- Recall: 0.431
- F1-score: 0.40
- False Positive Rate: 0.0816

Tier-2:
- Precision: 0.30
- Recall: 0.45
- F1-score: 0.36
- False Positive Rate: 0.1511

The difference in false positive rates indicates a potential fairness concern. Tier-2 has a smaller test sample, so further evaluation is required.

## 8. Limitations
- Model performance depends on the quality of input data.
- Historical patterns may not represent future customer behaviour.
- Recall is limited, so some refund requests may be missed.
- Fairness evaluation is based on a limited test sample.
- Predictions are not guaranteed outcomes.

## 9. Responsible Use
- High-risk predictions should receive human review.
- Customers should not be denied refunds solely based on model predictions.
- Monitor performance and fairness regularly.
- Protect customer data and restrict access to prediction outputs.

## 10. Monitoring
Monitor:
- Prediction distribution.
- Refund rate.
- Precision, recall and F1-score.
- Feature and data drift.
- False positive and false negative rates.
- Performance across city tiers.
