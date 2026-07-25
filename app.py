import streamlit as st
from core.document_processor import DocumentProcessor
from core.rag_engine import RAGEngine

# --- 1. PAGE SETUP ---
st.set_page_config(
    page_title="Enterprise RAG Portal",
    page_icon="🧠",
    layout="wide"
)

# --- 2. INITIALIZE CACHED ENGINES & SESSION STATE ---
@st.cache_resource
def load_document_processor():
    return DocumentProcessor()

@st.cache_resource
def load_rag_engine():
    return RAGEngine(model_name="llama3.2:1b")

doc_processor = load_document_processor()
rag_engine = load_rag_engine()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_processed" not in st.session_state:
    st.session_state.document_processed = False

# --- 3. SIDEBAR CONTROLS ---
with st.sidebar:
    st.title("📁 Knowledge Base")
    st.caption("Enterprise Vector RAG Engine")
    st.markdown("---")
    
    uploaded_file = st.file_uploader("Upload Target PDF", type=["pdf"])
    
    if uploaded_file and not st.session_state.document_processed:
        with st.spinner("Extracting & Vectorizing Document Chunks..."):
            raw_text = doc_processor.extract_text_from_pdf(uploaded_file)
            
            if len(raw_text) > 0:
                chunk_count = doc_processor.process_and_vectorize(raw_text)
                st.session_state.document_processed = True
                st.success(f"Loaded '{uploaded_file.name}'!")
                st.info(f"**Indexed Chunks:** {chunk_count}\n\n**Raw Length:** {len(raw_text)} chars")
            else:
                st.error("Could not extract readable text from this PDF.")
                
    st.markdown("---")
    if st.button("🗑️ Reset Session", use_container_width=True):
        st.session_state.messages = []
        st.session_state.document_processed = False
        st.rerun()

# --- 4. MAIN INTERFACE ---
st.subheader("🧠 Enterprise Local RAG Interface", divider="blue")

if st.session_state.document_processed:
    st.success("🟢 **Vector Knowledge Active:** Answers will be grounded in your uploaded document chunks.")
else:
    st.warning("🟡 **No Knowledge Base Attached:** Operating on base LLM general knowledge.")

# Render previous dialogue AND their persistent source chunks
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        # Render the expander box for historical responses if context exists
        if message.get("context"):
            with st.expander("🔍 View Extracted PDF Source Chunks (Proof of RAG)"):
                st.info(message["context"])

# --- 5. CHAT EXECUTION FLOW ---
if user_input := st.chat_input("Ask anything about your document..."):
    
    # 1. Render User Input
    with st.chat_message("user"):
        st.markdown(user_input)
    # Save user message (without context)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # 2. Vector Search Retrieval
    context = ""
    if st.session_state.document_processed:
        context = doc_processor.search_relevant_chunks(user_input, top_k=3)
        
    # 3. Stream Answer & Display Proof
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        
        # Stream response token-by-token
        for token in rag_engine.generate_stream_response(user_input, st.session_state.messages, context):
            full_response += token
            placeholder.markdown(full_response + "▌")
            
        placeholder.markdown(full_response)
        
        # Display proof box live on screen
        if context:
            with st.expander("🔍 View Extracted PDF Source Chunks (Proof of RAG)"):
                st.info(context)
                
        # 🟢 CRITICAL FIX: Save response AND context so it persists after st.rerun()
        st.session_state.messages.append({
            "role": "assistant",
            "content": full_response,
            "context": context
        })
        st.rerun()