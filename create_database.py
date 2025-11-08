
import chromadb
import json
import os
import google.generativeai as genai
import argparse

from dotenv import load_dotenv

load_dotenv()

# Configure the Gemini API key
gemini_api_key = os.environ.get('GEMINI_API_KEY')
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables.")
genai.configure(api_key=gemini_api_key)

def create_chroma_collection(db_path='db', collection_name='house_listings'):
    """Creates a ChromaDB collection."""
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_or_create_collection(collection_name)
    return collection

def generate_embeddings_and_store(collection, listings):
    """Generates embeddings for listings and stores them in ChromaDB."""
    if collection.count() > 0:
        print("Collection already contains data. Skipping ingestion.")
        return
        
    for i, listing in enumerate(listings):
        # Create a descriptive string for embedding
        description = f"Area: {listing['locality']}, Price: {listing['price']}, Size: {listing['size_sqft']} sqft, Rooms: {listing['rooms']}, Bathrooms: {listing['bathrooms']}, Floor: {listing['floor']}"
        
        # Generate embedding
        response = genai.embed_content(
            model="models/embedding-001",
            content=description,
            task_type="retrieval_document"
        )
        embedding = response['embedding']
        # print(f"Listing is {listing}, and embedding is {embedding}")
        
        # Store in ChromaDB
        collection.add(
            ids=[str(listing['id'])],
            embeddings=[embedding],
            documents=[description],
            metadatas=[listing]
        )
    print(f"Successfully added {len(listings)} listings to the '{collection.name}' collection.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a ChromaDB database from house listings.')
    parser.add_argument('--db-path', type=str, default='db', help='The path to the ChromaDB database.')
    parser.add_argument('--listings-file', type=str, default='listings2.json', help='The path to the listings JSON file.')
    args = parser.parse_args()

    # Load the listings data
    with open(args.listings_file, 'r') as f:
        listings_data = json.load(f)

    # Create ChromaDB collection
    house_listings_collection = create_chroma_collection(db_path=args.db_path)

    # Generate embeddings and store the data
    generate_embeddings_and_store(house_listings_collection, listings_data)
