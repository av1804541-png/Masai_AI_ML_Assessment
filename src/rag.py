
from sentence_transformers import SentenceTransformer, util
import re

def load_policies(path="data/raw/policies.md"):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = re.split(r"(?=## P\d+ - )", text)
    return [
        c.strip() for c in chunks
        if c.strip() and re.search(r"^## P\d+ -", c)
    ]

model = SentenceTransformer("all-MiniLM-L6-v2")

policy_chunks = load_policies()
policy_embeddings = model.encode(
    policy_chunks, convert_to_tensor=True
)

def retrieve_policy(question, top_k=3):
    q_embedding = model.encode(
        question, convert_to_tensor=True
    )
    scores = util.cos_sim(q_embedding, policy_embeddings)[0]
    indices = scores.topk(
        k=min(top_k, len(policy_chunks))
    ).indices

    return [
        {
            "policy": policy_chunks[i.item()],
            "score": scores[i.item()].item()
        }
        for i in indices
    ]
