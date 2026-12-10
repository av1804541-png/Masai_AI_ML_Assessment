
# Customer Support AI/ML Project

## Project Overview
An end-to-end AI/ML customer support system for order management,
refund risk prediction, policy retrieval and complaint handling.

## Project Parts

### Part A - Data Cleaning and Feature Engineering
- Data auditing and duplicate removal.
- Missing value handling.
- Feature engineering.
- Cleaned and processed datasets.

### Part B - Machine Learning
- Customer segmentation using KMeans.
- Refund risk prediction using Random Forest.
- Model evaluation and fairness analysis.

### Part C - NLP and Text Classification
- Text preprocessing.
- Bag of Words and TF-IDF.
- Sentence embeddings.
- Text classification models.

### Part D - Retrieval-Augmented Generation
- Policy document chunking.
- Semantic search using MiniLM embeddings.
- Policy retrieval and evaluation.

### Part E - AI Customer Support Agent
- Order lookup tools.
- Refund and delivery status tools.
- Support ticket creation.
- Conversation memory.

### Part F - API and Deployment
- FastAPI application.
- GET /health endpoint.
- POST /predict-risk endpoint.
- POST /triage endpoint.
- POST /ask endpoint.
- Input validation and error handling.
- Single and batch prediction.
- Batch vs real-time consistency testing.

## Model Performance
- Model: Random Forest
- ROC-AUC: 0.7790
- F1-score: 0.3895
- Threshold: 0.50

## API Testing
See `docs/api_log.md`.

## Model Documentation
See `docs/model_card.md`.

## Monitoring
See `docs/monitoring_signals.md`.

## Responsible AI
See `docs/responsible_ai_checklist.md`.

## Project Structure

- `data/raw/` - Original datasets and policies
- `data/processed/` - Cleaned datasets and outputs
- `src/` - Source code
- `models/` - Saved ML models
- `docs/` - Reports and documentation
- `prompts/` - System prompts
- `app.py` - FastAPI application

## Running the API

Run from the project root:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```
