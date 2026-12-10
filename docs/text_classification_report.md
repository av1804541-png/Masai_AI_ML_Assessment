
# Part C: Ticket Text Classification

## 1. Dataset
- Total tickets: 900
- Categories: 6
- Training samples: 720
- Testing samples: 180

## 2. Text Preprocessing
- Lowercase conversion
- URL and email removal
- Special character and digit removal
- Stopword removal
- Stemming

## 3. Bag of Words and TF-IDF
- Vocabulary size: 194
- Feature matrix shape: (900, 194)

## 4. Manual TF-IDF
Manual TF-IDF was implemented using smoothed IDF and L2 normalization.
Maximum absolute difference from sklearn TF-IDF: 1.11e-16.

## 5. Model Comparison

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| TF-IDF + Logistic Regression | 94.44% | 0.94 |
| Sentence Embeddings + PyTorch MLP | 79.44% | 0.80 |

## 6. Conclusion
TF-IDF + Logistic Regression performed better on this dataset,
achieving 94.44% accuracy compared with 79.44% for the
Sentence Embeddings + PyTorch MLP model.
Therefore, TF-IDF + Logistic Regression is selected as the
best-performing ticket classification model.
