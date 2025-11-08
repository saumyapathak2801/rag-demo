
import chromadb
import google.generativeai as genai
import os
import argparse

from dotenv import load_dotenv

load_dotenv()

# Configure the Gemini API key
gemini_api_key = os.environ.get('GEMINI_API_KEY')
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables.")
genai.configure(api_key=gemini_api_key)

def query_chroma_collection(db_path='db', collection_name='house_listings', query_text=''):
    """Queries a ChromaDB collection."""
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_collection(collection_name)

    # Generate embedding for the query
    response = genai.embed_content(
        model="models/embedding-001",
        content=query_text,
        task_type="retrieval_query"
    )
    query_embedding = response['embedding']

    # Query the collection
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Query the house listings database.')
    parser.add_argument('query', type=str, help='The natural language query.')
    parser.add_argument('--db-path', type=str, default='db', help='The path to the ChromaDB database.')
    args = parser.parse_args()
    query = args.query.strip()

    # Query the collection
    search_results = query_chroma_collection(db_path=args.db_path, query_text=query)

    if not search_results['documents'][0]:
        print("No results found for your query.")
    else:
        # Create the prompt for the LLM
        prompt = f"""
        Query: {query}
        
        Search Results:
        {search_results['documents'][0]}
        
        Please provide a summary of the search results in relation to the query.
        """

        # Call the Gemini API
        model = genai.GenerativeModel('models/gemini-pro-latest')
        response = model.generate_content(prompt)

        # Print the response
        print("LLM Response:")
        print(response.text)

