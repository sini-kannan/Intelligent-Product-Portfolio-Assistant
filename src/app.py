import streamlit as st
import os
import shutil
from src.config import DATA_PATH, VECTOR_STORE_PATH
from src.vector_store import load_document, create_vector_store, get_vector_store
from src.assistant import get_assistant_agent
from langchain_community.callbacks import StreamlitCallbackHandler

st.set_page_config(page_title="Product Portfolio Assistant", page_icon="🤖")

def init_page():
    st.header("🤖 Intelligent Product Portfolio Assistant")
    st.sidebar.title("Options")

def save_uploaded_file(uploaded_file):
    if not os.path.exists(DATA_PATH):
        os.makedirs(DATA_PATH)
    file_path = os.path.join(DATA_PATH, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path

def main():
    init_page()
    
    # Sidebar: Document Upload
    uploaded_files = st.sidebar.file_uploader("Upload Product Docs (PDF/TXT)", accept_multiple_files=True)
    
    if st.sidebar.button("Process Documents"):
        if uploaded_files:
            with st.spinner("Processing documents..."):
                all_docs = []
                for uploaded_file in uploaded_files:
                    file_path = save_uploaded_file(uploaded_file)
                    docs = load_document(file_path)
                    all_docs.extend(docs)
                
                # Create/Update Vector Store
                create_vector_store(all_docs)
                st.sidebar.success("Ingestion Complete!")
        else:
            st.sidebar.warning("Please upload files first.")

    # Initialize Agent
    vector_store = get_vector_store()
    
    if vector_store:
        agent = get_assistant_agent(vector_store)
        
        # Chat Interface
        if "messages" not in st.session_state:
            st.session_state["messages"] = [{"role": "assistant", "content": "Hello! I can help you with questions about the product portfolio or draft emails. What do you need?"}]

        for msg in st.session_state.messages:
            st.chat_message(msg["role"]).write(msg["content"])

        if prompt := st.chat_input():
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.chat_message("user").write(prompt)
            
            with st.chat_message("assistant"):
                st_callback = StreamlitCallbackHandler(st.container())
                response = agent.run(prompt, callbacks=[st_callback])
                st.session_state.messages.append({"role": "assistant", "content": response})
                st.write(response)
    else:
        st.info("Please upload documents to start the knowledge base.")

if __name__ == "__main__":
    main()
