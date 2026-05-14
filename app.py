import streamlit as st
import polars as pl
import os
import plotly.express as px
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq Client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def generate_eda_summary(df):
    """Extracts statistical metadata using Polars."""
    rows, cols = df.shape
    columns = df.columns
    missing_values = df.null_count().to_dicts()[0]
    data_types = {col: str(dtype) for col, dtype in df.schema.items()}
    summary_stats = df.describe().to_dicts()
    sample_data = df.head(3).to_dicts()

    return {
        "shape": f"{rows} rows, {cols} columns",
        "columns": columns,
        "missing_values": missing_values,
        "data_types": data_types,
        "summary_stats": summary_stats,
        "sample_data": sample_data
    }

def get_llm_report(eda_data):
    """Sends Polars-extracted metadata to Groq for analysis."""
    prompt = f"""
    You are an expert Data Scientist. I am providing you with the metadata of a dataset. 
    Please generate a professional, human-readable Exploratory Data Analysis (EDA) report.
    
    - Shape: {eda_data['shape']}
    - Columns: {eda_data['columns']}
    - Data Types: {eda_data['data_types']}
    - Missing Values: {eda_data['missing_values']}
    - Summary Statistics: {eda_data['summary_stats']}
    - Sample Data: {eda_data['sample_data']}
    
    Please structure your report with:
    1. Executive Summary (What is this data about?)
    2. Data Quality Audit (Highlight missing values or weird data types)
    3. Key Insights (What do the averages and distributions tell us?)
    4. Recommendations (What should we do next with this data?)
    
    Format the output in clean Markdown.
    """

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a professional data analyst. Provide insights in clean Markdown."},
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile",  # FIXED: Changed to valid Groq model
        temperature=0.2, 
    )
    
    return chat_completion.choices[0].message.content


def handle_chat_query(eda_data, user_query, chat_history):
    """Handles follow-up questions about the data using chat history for context."""
    system_prompt = f"""
    You are a helpful Data Science Assistant. Use the following dataset metadata to answer user questions:
    - Shape: {eda_data['shape']}
    - Columns: {eda_data['columns']}
    - Missing Values: {eda_data['missing_values']}
    - Summary Stats: {eda_data['summary_stats']}
    
    Be concise, professional, and explain technical terms simply.
    """
    
    messages = [{"role": "system", "content": system_prompt}]
    for msg in chat_history:
        messages.append(msg)
    messages.append({"role": "user", "content": user_query})

    response = client.chat.completions.create(
        messages=messages,
        model="llama-3.3-70b-versatile",
        temperature=0.3
    )
    
    return response.choices[0].message.content

# --- STREAMLIT UI ---

st.set_page_config(page_title="GenAI Data Analyst", layout="wide")

st.title("📊 GenAI Data Analyst")
st.write("Upload a dataset to instantly generate an AI-powered insights report.")

uploaded_file = st.file_uploader(
    "Choose a dataset", 
    type=["csv", "parquet", "xlsx", "json"]
)

if uploaded_file is not None:
    try:
        file_extension = uploaded_file.name.split('.')[-1].lower()
        
        # FIXED: Initialize session state FIRST so it persists across button clicks
        if "df" not in st.session_state:
            if file_extension == 'csv':
                st.session_state.df = pl.read_csv(uploaded_file)
            elif file_extension == 'parquet':
                st.session_state.df = pl.read_parquet(uploaded_file)
            elif file_extension == 'xlsx':
                st.session_state.df = pl.read_excel(uploaded_file)
            elif file_extension == 'json':
                st.session_state.df = pl.read_json(uploaded_file)
            else:
                st.error("Unsupported file format!")
                st.stop()
        
        # ALWAYS use the dataframe from session state
        df = st.session_state.df
            
        st.write(f"### 🔍 Data Preview (`.{file_extension}` file)")
        st.dataframe(df.head(10)) 
        
        # 4.INTERACTIVE VISUALIZATIONS
        st.write("### 📈 Interactive Data Visualizations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("#### Column Distribution")
            selected_col = st.selectbox("Select a column to visualize:", df.columns)
            
            unique_count = df[selected_col].n_unique()
            if unique_count > 20 and df[selected_col].dtype in pl.NUMERIC_DTYPES:
                fig = px.histogram(df, x=selected_col, title=f"Distribution of {selected_col}")
            else:
                counts = df[selected_col].value_counts()
                fig = px.bar(counts, x=selected_col, y="count", title=f"Counts of {selected_col}")
                
            st.plotly_chart(fig, use_container_width=True)
            
        with col2:
            st.write("#### Correlation Heatmap")
            numeric_cols = [col for col in df.columns if df[col].dtype in pl.NUMERIC_DTYPES]
            
            if len(numeric_cols) > 1:
                corr_matrix = df.select(numeric_cols).to_pandas().corr()
                fig_corr = px.imshow(
                    corr_matrix, 
                    text_auto=".2f", 
                    color_continuous_scale="RdBu_r",
                    title="Numeric Correlation Heatmap"
                )
                st.plotly_chart(fig_corr, use_container_width=True)
            else:
                st.info("Not enough numeric columns to generate a correlation heatmap.")
                
        st.markdown("---")

        st.sidebar.header("🛠️ Smart Data Cleaning")

        # FIXED: Proper Polars syntax to check for total nulls
        has_nulls = sum(df.null_count().to_dicts()[0].values()) > 0
        has_duplicates = df.is_duplicated().any()

        if has_nulls:
            st.sidebar.warning("Missing values detected!")
            if st.sidebar.button("Fill Nulls with Mean/Mode"):
                # Polars cleaning logic
                cleaned_df = df.clone()
                for col in df.columns:
                    if df[col].dtype in pl.NUMERIC_DTYPES:
                        # Polars strict type checking for mean calculation
                        mean_val = df[col].drop_nulls().mean()
                        if mean_val is not None:
                            cleaned_df = cleaned_df.with_columns(pl.col(col).fill_null(mean_val))
                    else:
                        cleaned_df = cleaned_df.with_columns(pl.col(col).fill_null("Unknown"))
                
                # FIXED: Proper indentation so this only happens when the button is clicked!
                st.session_state.df = cleaned_df
                st.sidebar.success("Nulls filled!")
                st.rerun() 

        if has_duplicates:
            st.sidebar.warning("Duplicate rows found!")
            if st.sidebar.button("Remove Duplicate Rows"):
                st.session_state.df = df.unique()
                st.sidebar.success("Duplicates removed!")
                st.rerun()

        # 2. Add a Reset Button
        if st.sidebar.button("Reset to Original Data"):
            del st.session_state.df
            st.rerun()

        st.sidebar.markdown("---")
        st.sidebar.write("### 💾 Export Data")

        csv_data = st.session_state.df.to_pandas().to_csv(index=False).encode('utf-8')

        st.sidebar.download_button(
            label="Download Cleaned CSV",
            data=csv_data,
            file_name=f"cleaned_{uploaded_file.name.split('.')[0]}.csv",
            mime="text/csv"
        )
        
        # 5.AI Chat Interface
        st.markdown("---")
        st.write("### 💬 Chat with your Data")

        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("Ask a question about your data (e.g., 'Which columns have the most missing values?')"):
            with st.chat_message("user"):
                st.markdown(prompt)
            
            st.session_state.messages.append({"role": "user", "content": prompt})

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    eda_metadata = generate_eda_summary(df)
                    response = handle_chat_query(eda_metadata, prompt, st.session_state.messages[:-1])
                    st.markdown(response)
            
            st.session_state.messages.append({"role": "assistant", "content": response})

        if st.sidebar.button("Generate Executive Report"):
             with st.spinner("Generating full report..."):
                eda_metadata = generate_eda_summary(df)
                report = get_llm_report(eda_metadata)
                st.sidebar.markdown(report)
                
    except Exception as e:
        st.error(f"Could not process the file: {str(e)}")