import streamlit as st
from engine import SearchEngine

st.set_page_config(page_title="NeuralSearch", page_icon="🧠")

# Initialize Engine (Cached so it doesn't reload every click)
@st.cache_resource
def get_engine():
    return SearchEngine()

engine = get_engine()

# --- UI Layout ---
st.title("🧠 NeuralSearch")
st.markdown("Search your notes by **meaning**, not just keywords.")

# Sidebar: Input Data
with st.sidebar:
    st.header("1. Add Knowledge")
    data_input = st.text_area("Paste facts here (one per line):", height=200, 
                              value="Python is great for AI.\nJava is good for enterprise.\nCats are fluffy.\nDogs are loyal.")
    if st.button("Train Model"):
        docs = [line.strip() for line in data_input.split('\n') if line.strip()]
        engine.index(docs)
        st.success(f"Learned {len(docs)} facts!")

# Main Screen: Search
st.header("2. Ask a Question")
query = st.text_input("What are you looking for?")

if query:
    results = engine.search(query)
    for res in results:
        # Dynamic UI: Green for high confidence, Red for low
        color = "green" if res['score'] > 0.5 else "red"
        st.markdown(f"**Confidence:** :{color}[{res['score']:.2f}]")
        st.info(res['text'])