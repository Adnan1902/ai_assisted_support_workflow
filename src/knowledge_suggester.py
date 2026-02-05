import pandas as pd
from sklearn.feature_extraction.text import TfidVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#Load data
sops = pd.read_csv("data/sample_sops.csv")
tickets = pd.read_csv("data/sample_tickets.csv")

#Preparing SOP text
sops["combined_text"] = (
    sops["title"] + " " +
    sops["description"] + " " +
    sops["keywords"]
)

vectorizer = TfidVectorizer(stop_words="english")

sop_vectors = vectorizer.fit_transform(sops["combined_text"])
ticket_vectors = vectorizer.transform(tickets["description"])

for idx, ticket in tickets.iterrows():
    similarities = cosine_similarity(ticket_vectors[idx], sop_vectors).flatten()
    best_match_idx = similarities.argmax()

    print("\n---")
    print(f"Ticket ID: {ticket['ticket_id']}")
    print(f"Issue: {ticket['description']}")
    print(f"Suggestes SOP: {sops.iloc[best_match_idx]['title']}")
    print(f"Confidence Score: {round(similarities[best_match_idx], 2)}")
    print(f"Reasoning: Semantic and keyword similarity")
    print("Status: Recommendation only - awaiting engineer approval")