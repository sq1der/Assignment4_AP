# 🧠 Web-Search & Vision Chatbot (Assignment 4)

**Author:** Aman Belgybay   

---

## 📖 Project Description
This project implements an intelligent **AI chatbot** built with **Streamlit** that can:
- 🔍 Search the web for relevant information  
- 💬 Generate natural-language summaries using **Cohere** and **LangChain**  
- 🖼️ Analyze related images from the web using **Ollama’s LLaVA** vision model  

It demonstrates a combination of **web search**, **text understanding**, and **image analysis** inside an interactive Streamlit interface.

---

## 📂 Files Overview

| File | Description |
|------|--------------|
| `Assignment4.py` | Core chatbot — performs Google Custom Search and summarizes results using Cohere. |
| `task2.py` | Extended chatbot — adds web-image scraping and visual analysis with Ollama (LLaVA). |

---

## ⚙️ Key Features
- **Web Search:** Retrieves top 5 Google results for any user query.  
- **AI Response Generation:** Uses `LangChain` prompt templates + `Cohere` model `command-xlarge-nightly`.  
- **Image Scraping & Analysis:** Extracts and analyzes images from Google Images using **BeautifulSoup**, **Pillow**, and **Ollama LLaVA**.  
- **Parallel Processing:** Text and image tasks run simultaneously using `ThreadPoolExecutor`.  
- **Streamlit Interface:** Clean and interactive UI for entering questions and viewing generated responses.

---

## 🧰 Technologies Used
- Python 3.8 or higher  
- Streamlit  
- LangChain  
- Cohere API  
- Ollama (LLaVA model)  
- Google Custom Search API  
- BeautifulSoup 4  
- Requests  
- Pillow (PIL)  
- concurrent.futures  

---

## 📁 Project Structure
```

/project-root
├─ Assignment4.py        # Web Search + Cohere Chatbot
├─ task2.py              # Web + Vision Chatbot
├─ requirements.txt
└─ README.md

```

---

## 🔑 Environment Variables
Create a `.env` file in your project root with the following content:

```

COHERE_API_KEY=your_cohere_api_key
GOOGLE_API_KEY=your_google_api_key
GOOGLE_CSE_ID=your_search_engine_id
OLLAMA_HOST=[http://localhost:11434](http://localhost:11434)

````

> ⚠️ Do **not** commit real API keys — add `.env` to your `.gitignore`.

---

## 💻 Installation Guide

### 1️⃣ Clone the repository
```bash
git clone <REPO_URL>
cd project-root
````

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Set up your `.env` file

Use the variables shown above.

---

## ▶️ Running the Applications

### For the text chatbot:

```bash
streamlit run Assignment4.py
```

### For the web + image chatbot:

```bash
streamlit run task2.py
```

Then open the local Streamlit URL (usually **[http://localhost:8501](http://localhost:8501)**).

---

## 🧪 Example Usage

1. Enter a query, for example:

   ```
   What is quantum computing?
   ```
2. The chatbot will:

   * Show the top 5 search results
   * Generate a summarized explanation via Cohere
   * *(In `task2.py`)* scrape and describe related images using Ollama LLaVA

---

## ⚠️ Notes

* Google Custom Search API may require billing for frequent requests.
* Cohere and Ollama APIs have usage limits — monitor tokens and requests.
* Be mindful of copyright when scraping images.

---

## 📦 Example requirements.txt

If you don’t have one yet, use this as a base:

```
streamlit
requests
google-api-python-client
langchain
cohere
chromadb
beautifulsoup4
ollama
Pillow
```

---

## 📄 License

You may use the **MIT License** or keep it open for educational purposes.
*(To add a license file, create `LICENSE` with MIT text.)*

---

## 👥 Contact

* **Aman Belgybay** — [add email or GitHub link]
* **Zulkash Nurpeiis** — [add email or GitHub link]

---

⭐ *If you found this project useful, consider giving it a star on GitHub!*

```

---