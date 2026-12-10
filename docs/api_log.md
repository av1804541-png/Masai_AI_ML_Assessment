
# API Testing Log

## 1. GET /health
- Status: 200 OK
- Response: API is running.

## 2. POST /predict-risk

### Example 1 - High Risk
- Status: 200
- Probability: 0.585378
- Prediction: 1
- Risk: High

### Example 2 - Low Risk
- Status: 200
- Probability: 0.164339
- Prediction: 0
- Risk: Low

### Example 3 - Low Risk
- Status: 200
- Probability: 0.110247
- Prediction: 0
- Risk: Low

### Invalid Request
- Input: Empty order dictionary
- Status: 422
- Result: Missing required features.

### Response Time
- 146.42 ms

## 3. POST /triage

### Example 1 - Late Delivery
- Status: 200
- Order ID: ORD001627
- Promised ETA: 33 minutes
- Actual Delivery: 57 minutes
- Delay: 24 minutes
- Action: delivery

### Example 2 - Refund Status
- Status: 200
- Order ID: ORD001627
- Refund Requested: 0
- Status: No refund request recorded.
- Action: refund

### Example 3 - Missing Order ID
- Status: 200
- Agent result: Please provide a valid order ID.
- Action: ticket

### Invalid Request
- Input: Missing message
- Status: 422

### Response Time
- 61.44 ms

## 4. POST /ask

### Example 1 - Late Delivery Policy
- Status: 200
- Top retrieved policy: P03
- Second retrieved policy: P01
- Third retrieved policy: P12

### Example 2 - Missing Item Policy
- Status: 200
- Top retrieved policy: P03
- Similarity score: 0.64697

### Example 3 - Ticket Escalation
- Status: 200
- Top retrieved policy: P12
- Similarity score: 0.70006

### Invalid Request
- Input: Empty message
- Status: 422

### Response Time
- 57.04 ms

## 5. Batch vs Real-time Prediction
- Orders compared: 20
- Maximum probability difference: 5.551115123125783e-17
- Required tolerance: 1e-9
- Result: PASS

## 6. Summary
- All four endpoints tested.
- All three POST endpoints tested with three examples each.
- Invalid input validation tested.
- Batch and real-time predictions match within the required tolerance.
