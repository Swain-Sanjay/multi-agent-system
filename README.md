# 🤖 Multi-Agent Research System

A powerful **multi-agent research system** built using Python and LLMs to automate information gathering, processing, and analysis.

---

## 🚀 Overview

This project implements a **multi-agent architecture** where different agents collaborate to perform research tasks efficiently. It integrates external tools like search APIs and web scraping to generate structured insights.

---

## ✨ Features

* 🔹 Multi-agent workflow (modular & scalable)
* 🔹 LLM-powered reasoning and response generation
* 🔹 Web search integration (Tavily)
* 🔹 Web scraping using BeautifulSoup
* 🔹 Automated research report generation
* 🔹 Clean and extensible architecture

---

## 🛠️ Tech Stack

* **Python**
* **LLMs (OpenAI / Hugging Face)**
* **Tavily API**
* **BeautifulSoup**
* **Git & GitHub**

---

## 📂 Project Structure

```bash
.
├── agents.py          # Agent definitions
├── tools.py           # External tools (search, scraping)
├── main.py            # Entry point
├── pipeline.py        # Workflow logic
├── requirements.txt   # Dependencies
├── research_report.txt
└── .env               # API keys (not included in repo)
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/multi-agent-system.git
cd multi-agent-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key
HUGGINGFACE_API_KEY=your_huggingface_key
TAVILY_API_KEY=your_tavily_key
```

> ⚠️ Never share your API keys publicly.

---

## ▶️ Usage

Run the project:

```bash
python main.py
```

The system will:

* Perform research using agents
* Fetch data from web/search
* Generate a structured output

---

## 📊 Example Output

The generated research report will be saved in:

```bash
research_report.txt
```

---

## 🧠 How It Works

1. User provides a query
2. Agents collaborate using LLM reasoning
3. Tools fetch real-time data
4. Pipeline processes and compiles results
5. Final structured report is generated

---

## 📌 Future Improvements

* Add web-based UI
* Integrate more tools (APIs)
* Improve agent collaboration logic
* Add memory for long-term context

---

## 🤝 Contributing

Contributions are welcome!

* Fork the repo
* Create a new branch
* Submit a pull request

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👤 Author

**Sanjay Kumar Swain**

---

⭐ If you like this project, give it a star on GitHub!
