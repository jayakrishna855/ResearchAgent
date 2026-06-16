import requests


def get_embedding(prompt, model="nomic-embed-text"):
    """
    Get the embedding for the given prompt using the specified model.

    Args:
        prompt (str): The prompt to embed.
        model (str): The model to use for embedding. Default is "nomic-embed-text".

    Returns:
        list: The embedding vector.
    """
    if not prompt or not prompt.strip():
        return None

    url = "http://localhost:11434/api/embed"
    headers = {"Content-Type": "application/json"}
    data = {"input": prompt, "model": model}

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        embeddings = response.json().get("embeddings", [])
        return embeddings[0] if embeddings else None
    else:
        raise Exception(
            f"Error fetching embedding: {response.status_code}, {response.text}"
        )

if __name__ == "__main__":
    sample_prompt = "The sky is blue because of Rayleigh scattering."
    try:
        embedding = get_embedding(sample_prompt)
        print("Embedding Dimesion:", len(embedding))
        print("Embedding:", embedding)
    except Exception as e:
        print(f"Failed to get embedding: {e}")