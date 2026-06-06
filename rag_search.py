
import os
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim


def create_match_narratives(df):
    """Converts structured rows into descriptive text sentences for embedding."""
    narratives = []
    for _, row in df.iterrows():
        text = (
            f"Match between {row['Team 1']} and {row['Team 2']} played at {row['Venue']} "
            f"on {row['Match Date']}. Result: {row['Match Result']}. "
            f"The top scorer was {row['Top Scorer']} scoring {row['Top Score']} runs."
        )
        narratives.append(text)
    return narratives


def run_semantic_search_pipeline():
    print("🚀 Initializing Semantic Search Vector Pipeline...")

    # 1. Load data from Task 1 CSV
    csv_file = "match_data.csv"
    if not os.path.exists(csv_file):
        print(f"❌ Error: '{csv_file}' not found. Please execute your data collection script first.")
        return

    df = pd.read_csv(csv_file)
    print(f"📋 Successfully loaded {len(df)} match records for vector serialization.")

    # 2. Transform tabular rows into natural prose descriptions
    match_sentences = create_match_narratives(df)

    # 3. Load pre-trained lightweight SentenceTransformer model
    # This model runs highly efficiently locally on standard CPU architectures
    print("📥 Loading Transformer embedding model ('all-MiniLM-L6-v2')...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    # 4. Generate Embeddings for all text strings
    print("🧠 Encoding match records into dense vector space...")
    match_embeddings = model.encode(match_sentences, convert_to_tensor=True)
    print("✅ Vector database initialization complete.")

    # 5. Core Search Function
    def execute_search(query, top_k=3):
        # Embed incoming question
        query_embedding = model.encode(query, convert_to_tensor=True)

        # Compute Cosine Similarities across the vectors
        similarities = cos_sim(query_embedding, match_embeddings)[0].cpu().numpy()

        # Sort indices descending by match score
        top_indices = np.argsort(similarities)[::-1][:top_k]

        print(f"\n🔍 User Query: '{query}'")
        print("=" * 70)
        print(f"🎯 TOP {top_k} MOST SEMANTICALLY RELEVANT MATCHES:")
        print("=" * 70)
        for rank, idx in enumerate(top_indices):
            print(f"Rank {rank + 1} [Similarity Score: {similarities[idx]:.4f}]")
            print(f"📄 {match_sentences[idx]}\n")
        print("=" * 70)

    # --- AUTOMATED TEST SUITE RUNS ---
    # Assignment specified target evaluation phrase
    execute_search("Show me matches where the away team won")

    # Concept phrase test evaluating pattern matching capabilities
    execute_search("Find high scoring innings by individual players")


if __name__ == "__main__":
    run_semantic_search_pipeline()