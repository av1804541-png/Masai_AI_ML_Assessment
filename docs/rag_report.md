
# Part D: Policy Retrieval and RAG

## 1. Policy Document
- Source: data/raw/policies.md
- Total policies: 12 (P01 to P12)

## 2. Chunking
The policy handbook was split into 12 individual policy chunks.
The handbook title was excluded.

## 3. Embeddings
- Model: all-MiniLM-L6-v2
- Embedding dimensions: 384
- Embedding shape: (12, 384)

## 4. Retrieval
Cosine similarity was used to retrieve the most relevant policy.
Top-1 retrieval was evaluated on 12 test questions.

## 5. Evaluation Results
- Total questions: 12
- Correct retrievals: 12
- Incorrect retrievals: 0
- Top-1 accuracy: 100%

## 6. Limitations
Retrieval results can vary depending on question wording.
Some semantically similar policies may be confused.
The 100% result applies only to the selected 12 test questions.

## 7. Conclusion
The MiniLM embedding and cosine similarity retrieval system
correctly retrieved the expected policy for all 12 evaluation
questions. Further testing with varied customer queries is
recommended.
