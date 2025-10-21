import os
from dotenv import load_dotenv
import requests
from googleapiclient.discovery import build
from langchain.prompts import PromptTemplate
import cohere
import chromadb
from chromadb.config import Settings
import streamlit as st

# --- Загрузка переменных из .env ---
load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID")

# --- Инициализация клиентов ---
co = cohere.Client(COHERE_API_KEY)
client = chromadb.Client(Settings())

# --- Функции ---
def search_query(query, search_engine="google"):
    if search_engine == "google":
        service = build('customsearch', 'v1', developerKey=GOOGLE_API_KEY)
        res = service.cse().list(q=query, cx=GOOGLE_CSE_ID).execute()
        links = [item['link'] for item in res.get('items', [])]
        return links[:5]

def generate_response(query):
    template = PromptTemplate(
        input_variables=["query"],
        template="Answer the following query: {query}"
    )
    return template.format(query=query)

def process_with_cohere(prompt):
    response = co.generate(
        model='command-xlarge-nightly',
        prompt=prompt,
        max_tokens=300
    )
    return response.generations[0].text

collection = client.get_or_create_collection(name="web_embeddings")

def store_embeddings(data, embeddings):
    collection.add(documents=data, embeddings=embeddings)

def retrieve_similar(query_embedding):
    results = collection.query(query_embedding=query_embedding, n_results=5)
    return results

# --- Streamlit ---
def main():
    st.title("Chatbot with Web Search")
    query = st.text_input("Ask your question:")

    if query:
        st.write("🔍 Searching the web...")
        links = search_query(query)
        st.write("### Top search results:")
        for link in links:
            st.write(link)

        st.write("🧠 Processing query with LangChain and Cohere...")
        langchain_prompt = generate_response(query)
        response = process_with_cohere(langchain_prompt)

        st.write("### Chatbot Response:")
        st.write(response)

if __name__ == "__main__":
    main()
