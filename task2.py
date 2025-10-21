import os
from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
import streamlit as st
import ollama
import concurrent.futures
from PIL import Image
from io import BytesIO
import base64
from langchain.prompts import PromptTemplate
import cohere

# --- Загрузка переменных из .env ---
load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID")
OLLAMA_HOST = os.getenv("OLLAMA_HOST")

# --- Инициализация клиентов ---
co = cohere.Client(COHERE_API_KEY)
ollama.host = OLLAMA_HOST  # Устанавливаем хост Ollama

# --- Основные функции ---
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

def parse_images_from_web(query, num_images=3):
    url = f"https://www.google.com/search?tbm=isch&q={query.replace(' ', '+')}"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    image_urls = []
    for img in soup.find_all("img")[1:num_images+1]:
        img_url = img["src"]
        if img_url.startswith("http"):
            image_urls.append(img_url)
    return image_urls

def analyze_image_with_llava(image_url):
    response = requests.get(image_url)
    image = Image.open(BytesIO(response.content))

    buffered = BytesIO()
    image.save(buffered, format="PNG")
    img_base64 = base64.b64encode(buffered.getvalue()).decode()

    result = ollama.generate(
        model="llava",
        prompt="Describe this image in detail.",
        images=[img_base64]
    )
    return result["response"]

def search_query_google(query):
    url = f"https://www.googleapis.com/customsearch/v1?q={query}&key={GOOGLE_API_KEY}&cx={GOOGLE_CSE_ID}"
    response = requests.get(url)
    data = response.json()

    if "items" in data:
        links = [res["link"] for res in data["items"]]
        invalid_domains = ["feedproxy.google.com", "groups.google.com", "sites.google.com"]
        valid_links = [link for link in links if not any(bad in link for bad in invalid_domains)]
        return valid_links[:5] if valid_links else ["No valid results found."]
    else:
        return [f"Error: {data.get('error', {}).get('message', 'Unknown error')}"]

def run_parallel_processing(query):
    with concurrent.futures.ThreadPoolExecutor() as executor:
        web_future = executor.submit(process_with_cohere, generate_response(query))
        images_future = executor.submit(parse_images_from_web, query)

        web_summary = web_future.result()
        image_urls = images_future.result()
        
        image_descriptions = []
        for img_url in image_urls:
            image_descriptions.append(analyze_image_with_llava(img_url))
        
        final_conclusion = process_with_cohere(
            f"Summarize the following:\n\nWeb summary: {web_summary}\n\nImage insights: {image_descriptions}"
        )
        
        return web_summary, image_urls, image_descriptions, final_conclusion

# --- Streamlit ---
def main():
    st.title("Chatbot with Web & Vision Models")
    query = st.text_input("Enter your query (or link):")
    
    if query:
        st.write("⚙️ Processing in parallel...")
        web_summary, image_urls, image_descriptions, final_conclusion = run_parallel_processing(query)

        st.subheader("🌐 Web Data Summary")
        st.write(web_summary)

        st.subheader("🖼️ Image Analysis")
        for img_url, desc in zip(image_urls, image_descriptions):
            st.image(img_url, caption="Scraped Image")
            st.write(desc)

        st.subheader("🧩 Final Conclusion")
        st.write(final_conclusion)

if __name__ == "__main__":
    main()
