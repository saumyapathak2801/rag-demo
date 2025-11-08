# Real Estate Generative AI

This project is a demonstration of a Retrieval-Augmented Generation (RAG) system for querying a database of house listings using natural language. It uses ChromaDB for vector storage and Google Gemini for generating embeddings and responses.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/saumyapathak2801/rag-demo.git
    cd rag-demo
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your environment variables:**
    Create a `.env` file in the root of the project and add your Gemini API key:
    ```
    GEMINI_API_KEY="YOUR_API_KEY"
    ```

## Usage

1.  **Generate the data:**
    This step creates a `listings2.json` file with 100 dummy house listings.
    ```bash
    python generate_data.py
    ```

2.  **Create the database:**
    This script reads the `listings2.json` file, generates embeddings for each listing, and stores them in a ChromaDB database.
    ```bash
    python create_database.py --db-path my_database --listings-file my_listings.json
    ```
    You can customize the database path and the listings file using the `--db-path` and `--listings-file` arguments. The default values are `db` and `listings2.json` respectively.

3.  **Query the database:**
    Now you can query the database with a natural language query.
    ```bash
    python query_database.py "Find me a house in Downtown with 3 rooms" --db-path my_database
    ```
    You can specify the database path using the `--db-path` argument. The default value is `db`.
    The script will output a response from the Gemini model based on the retrieved listings.
