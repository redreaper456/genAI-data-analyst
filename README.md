# ⚡ GenAI Data Analyst

An intelligent, high-performance Exploratory Data Analysis (EDA) and AI-powered data cleaning platform built for modern data workflows.

This application enables users to upload datasets, instantly generate interactive visualizations, clean messy data automatically, and interact with an AI-powered Data Analyst Agent for deeper insights and faster decision-making.

Designed with performance, usability, and scalability in mind, the project leverages a modern Python stack featuring **Polars**, **Streamlit**, and **Groq LLM APIs**.

---
<img width="1918" height="880" alt="image" src="https://github.com/user-attachments/assets/a59cf5bb-7c73-4a24-94b6-a9a222d13b11" />

## ✨ Features

### 📂 Multi-Format Dataset Support

Upload and analyze datasets in multiple formats:

* CSV (`.csv`)
* Excel (`.xlsx`)
* Parquet (`.parquet`)
* JSON (`.json`)

---

### ⚡ High-Performance Data Processing

Powered by **Polars**, a Rust-based DataFrame engine that provides:

* Faster execution than Pandas
* Lower memory consumption
* Efficient handling of large datasets

---

### 📊 Automated Exploratory Data Analysis

Generate instant visual insights including:

* Histograms
* Bar charts
* Summary statistics
* Correlation heatmaps
* Distribution analysis

Built using **Plotly Express** for rich interactive visualizations.

---

### 🧹 Smart Data Cleaning

One-click utilities to:

* Handle missing values intelligently
* Remove duplicate rows
* Standardize data quality
* Refresh visualizations automatically after cleaning

---

### 🤖 AI Data Analyst Chat

Integrated with **Groq API** using **Llama 3.3 70B**.

Ask questions such as:

* *"Summarize the dataset quality"*
* *"Which columns are highly correlated?"*
* *"Identify anomalies in the data"*
* *"What trends can you detect?"*

The AI agent understands:

* Dataset schema
* Column metadata
* Statistical summaries
* Data structure

---

### 📥 Export Cleaned Data

Download processed datasets instantly as cleaned CSV files directly from the application sidebar.

---

# 🛠️ Tech Stack

| Category        | Technology                                                                         |
| --------------- | ---------------------------------------------------------------------------------- |
| Frontend/UI     | [Streamlit](https://streamlit.io?utm_source=chatgpt.com)                           |
| Data Processing | [Polars](https://pola.rs?utm_source=chatgpt.com)                                   |
| Visualization   | [Plotly Express](https://plotly.com/python/plotly-express/?utm_source=chatgpt.com) |
| AI/LLM Engine   | [Groq API](https://groq.com?utm_source=chatgpt.com)                                |
| Model Used      | `llama-3.3-70b-versatile`                                                          |
| Excel Support   | `fastexcel`                                                                        |
| Language        | Python                                                                             |

---

# 🚀 Installation & Setup

## Prerequisites

Before running the project, ensure you have:

* Python 3.8 or higher
* A Groq API key from [Groq Console](https://console.groq.com?utm_source=chatgpt.com)

---

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/genai-data-analyst.git

cd genai-data-analyst
```

---

## 2️⃣ Create a Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

# ▶️ Running the Application

Start the Streamlit development server:

```bash
streamlit run app.py
```

The application will launch automatically at:

```txt
http://localhost:8501
```

---

# 💡 Usage Guide

## Step 1 — Upload Dataset

Drag and drop your dataset into the uploader.

---

## Step 2 — Explore Visualizations

Analyze:

* Column distributions
* Data types
* Correlation heatmaps
* Statistical summaries

---

## Step 3 — Clean Data

Use sidebar utilities to:

* Fill missing values
* Remove duplicates
* Improve dataset consistency

---

## Step 4 — Chat with AI

Ask analytical questions in natural language.

Example prompts:

```txt
Summarize the overall data quality.

Which columns have the highest variance?

Detect possible outliers.

What business insights can be extracted?
```

---

## Step 5 — Export Results

Download the cleaned dataset directly as CSV.

---

# 📁 Suggested Project Structure

```bash
genai-data-analyst/
│
├── app.py
├── requirements.txt
├── .env
├── assets/
├── utils/
├── data/
└── README.md
```

---

# 🌟 Why This Project Stands Out

✅ Modern AI-integrated analytics workflow
✅ Production-style data engineering stack
✅ High-performance processing with Polars
✅ Interactive visual analytics
✅ Recruiter-friendly portfolio project
✅ Real-world LLM integration using Groq

---

# 🔮 Future Improvements

* PDF report generation
* Automated feature engineering
* Time-series forecasting support
* AI-generated dashboards
* Database connectivity (PostgreSQL/MySQL)
* User authentication
* Cloud deployment support

---

# 👨‍💻 Author

**Arnab Roy**

If you found this project useful, consider giving it a ⭐ on GitHub.

---

# 📜 License

This project is licensed under the MIT License.
