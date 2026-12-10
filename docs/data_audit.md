
# Part A: Data Audit Report

## 1. Dataset Overview

- Raw orders: 4080 rows, 21 columns.
- Raw tickets: 900 rows, 4 columns.
- Exact duplicate order rows: 80.
- Unique order IDs: 4000.
- Distinct customers: 1048.

## 2. Missing Values

order_id                  0
customer_id               0
order_date                0
order_hour                0
city                      0
city_tier                 0
cuisine_category          0
membership_level          0
payment_mode              0
weather                   0
items_count               0
order_value_inr           0
delivery_distance_km      0
promised_eta_min          0
actual_delivery_min       0
restaurant_rating       169
customer_age            195
customer_tenure_days      0
orders_last_90d           0
avg_order_value_inr       0
refund_requested          0

## 3. Five Number Summary

     order_value_inr  delivery_distance_km  actual_delivery_min  customer_age
min            95.00                   0.4                 13.0          18.0
25%           244.75                   2.4                 39.0          28.0
50%           312.00                   3.7                 49.0          41.0
75%           430.00                   5.4                 59.0          53.0
max          8874.00                  14.0                290.0          65.0

## 4. IQR Outlier Counts

order_value_inr         421
delivery_distance_km    106
actual_delivery_min     108
customer_age              0

Outliers are identified using the 1.5 × IQR rule.
They are flagged rather than deleted.

## 5. Correlation with Refund Requested

actual_delivery_min     0.334324
restaurant_rating      -0.120365
order_hour              0.076916
items_count             0.051157
orders_last_90d        -0.033670
avg_order_value_inr     0.033371
delivery_distance_km    0.019707
promised_eta_min        0.017014
customer_tenure_days   -0.015389
customer_age           -0.006183
order_value_inr         0.000405

Correlation indicates association, not causation.

## 6. Refund Rate by City Tier

           count  sum      mean  refund_rate_percent
city_tier                                           
Metro       3242  326  0.100555            10.055521
Tier-2       838  110  0.131265            13.126492

## 7. Cleaning Decisions

- Removed exact duplicate rows, keeping the first occurrence.
- Converted order_date to datetime using DD-MM-YYYY format.
- Filled missing restaurant_rating with its median.
- Filled missing customer_age with its median.
- Flagged high-value orders without deleting them.
- Preserved original raw files.

## 8. Feature Engineering

- order_month
- order_dayofweek
- is_weekend
- delay_min
- delay_ratio
- value_per_item
- distance_band
- membership_level_code
- One-hot encoded city_tier, cuisine_category,
  payment_mode and weather.

## 9. Final Output

- Cleaned orders: 4000 rows.
- Feature dataset: 4000 rows.
- Feature columns: 40.
- Missing values in cleaned orders: 0.
- Distance band missing values: 0.
