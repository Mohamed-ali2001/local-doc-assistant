# ui/app.py

import streamlit as st
import requests
import os

# --- 1. Config ---
st.set_page_config(page_title="Local Document AI Assistant", page_icon="🧠")

# You can change this if your FastAPI runs elsewhere
DEFAULT_API_URL = os.getenv("API_URL", "http://localhost:8000/v1")

st.sidebar.title("⚙️ Settings")
api_url = st.sidebar.text_input("FastAPI URL", value=DEFAULT_API_URL)

st.title("📄 Local Document AI Assistant")
st.write("Ingest your documents, then ask questions grounded in them.")

# --- 2. Ingestion section ---
st.header("1. Ingest documents")

tab1, tab2 = st.tabs(["📤 Upload PDF", "📝 Paste text"])

with tab1:
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    if uploaded_file is not None:
        if st.button("Ingest PDF"):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            try:
                resp = requests.post(f"{api_url}/ingest-pdf", files=files, timeout=60)
                resp.raise_for_status()
                data = resp.json()
                st.success(f"Ingested {data.get('chunks_added', 0)} chunks from {data.get('source')}")
            except Exception as e:
                st.error(f"Error while ingesting PDF: {e}")

with tab2:
    text_input = st.text_area("Paste some text to index", height=200, placeholder="e.g. notes on FEM, Lax-Milgram, ML concepts...")
    source_name = st.text_input("Source name (optional)", value="manual")
    if st.button("Ingest text"):
        if text_input.strip() == "":
            st.warning("Please paste some text first.")
        else:
            payload = {"text": text_input, "source": source_name}
            try:
                resp = requests.post(f"{api_url}/ingest-text", json=payload, timeout=30)
                resp.raise_for_status()
                data = resp.json()
                st.success(f"Ingested {data.get('chunks_added', 0)} chunks ✅")
            except Exception as e:
                st.error(f"Error while ingesting text: {e}")

# --- 3. Ask section ---
st.header("2. Ask your documents")

query = st.text_input("Your question", placeholder="e.g. What does the Lax-Milgram theorem guarantee?")
k = st.slider("How many chunks to retrieve (k)", min_value=1, max_value=10, value=5)

if st.button("Ask"):
    if query.strip() == "":
        st.warning("Please enter a question.")
    else:
        payload = {"query": query, "k": k}
        try:
            resp = requests.post(f"{api_url}/ask", json=payload, timeout=60)
            resp.raise_for_status()
            data = resp.json()

            # show answer
            st.subheader("💡 Answer")
            st.write(data["answer"])

            # show sources
            st.subheader("📚 Sources used")
            for i, ctx in enumerate(data.get("contexts", []), start=1):
                with st.expander(f"Source [{i}] - {ctx.get('metadata', {}).get('source', 'unknown')}"):
                    st.write(ctx.get("document", ""))
                    dist = ctx.get("distance")
                    if dist is not None:
                        st.caption(f"Similarity score: {dist:.4f}")

        except Exception as e:
            st.error(f"Error while asking the assistant: {e}")
