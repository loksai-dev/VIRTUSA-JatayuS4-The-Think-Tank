import os
import json
import time
import uuid
import hashlib
from datetime import datetime
from typing import List, Dict, Optional, Tuple
import streamlit as st
import pandas as pd
import numpy as np
from atlassian import Confluence
import requests
from io import BytesIO
import PyPDF2
from docx import Document
import google.generativeai as genai
from sentence_transformers import SentenceTransformer
import faiss
from dotenv import load_dotenv
from config import *
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu

# Load environment variables
load_dotenv()

class ConfluenceManager:
    """Handle all Confluence operations"""
    
    def __init__(self):
        self.confluence = Confluence(
            url=CONFLUENCE_URL,
            username=CONFLUENCE_USER,
            password=CONFLUENCE_TOKEN,        cloud=True
        )
        self.space_key = CONFLUENCE_SPACE
        self.parent_page_id = CONFLUENCE_PARENT_ID
    
    def create_document_page(self, title: str, content: str, metadata: Dict) -> str:
        """Create a new Confluence page for uploaded document"""
        try:
            # Escape content for HTML
            html_content = content.replace('\n', '<br>')
            page_content = f"""
            <h2>Document Information</h2>
            <p><strong>Upload Date:</strong> {metadata.get('upload_date', 'Unknown')}</p>
            <p><strong>File Type:</strong> {metadata.get('file_type', 'Unknown')}</p>
            <p><strong>Size:</strong> {metadata.get('file_size', 'Unknown')} bytes</p>
            
            <h2>Content</h2>
            <div style="border: 1px solid #ccc; padding: 10px; background-color: #f9f9f9;">
            {html_content}
            </div>
            """
            
            page = self.confluence.create_page(
                space=self.space_key,
                title=title,
                body=page_content,
                parent_id=self.parent_page_id
            )
            return page['id']
        except Exception as e:
            st.error(f"Error creating Confluence page: {str(e)}")
            return None
    
    def delete_page(self, page_id: str) -> bool:
        """Delete a Confluence page"""
        try:
            self.confluence.remove_page(page_id)
            return True
        except Exception as e:
            st.error(f"Error deleting Confluence page: {str(e)}")
            return False
    
    def get_page_content(self, page_id: str) -> str:
        """Get content from a Confluence page"""
        try:
            page = self.confluence.get_page_by_id(page_id, expand='body.storage')
            return page['body']['storage']['value']
        except Exception as e:
            st.error(f"Error fetching page content: {str(e)}")
            return ""
    
    def search_pages(self, query: str, space_key: str = None) -> List[Dict]:
        """Search for pages in Confluence"""
        try:
            if not space_key:
                space_key = self.space_key
            
            results = self.confluence.cql(
                f'space = "{space_key}" AND text ~ "{query}"',
                limit=10
            )
            return results.get('results', [])
        except Exception as e:
            st.error(f"Error searching Confluence: {str(e)}")
            return []

class DocumentProcessor:
    """Process different document types"""
    
    @staticmethod
    def extract_text_from_pdf(file_content: bytes) -> str:
        """Extract text from PDF"""
        try:
            pdf_reader = PyPDF2.PdfReader(BytesIO(file_content))
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            st.error(f"Error extracting text from PDF: {str(e)}")
            return ""
    
    @staticmethod
    def extract_text_from_docx(file_content: bytes) -> str:
        """Extract text from DOCX"""
        try:
            doc = Document(BytesIO(file_content))
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            st.error(f"Error extracting text from DOCX: {str(e)}")
            return ""
    
    @staticmethod
    def extract_text_from_txt(file_content: bytes) -> str:
        """Extract text from TXT"""
        try:
            return file_content.decode('utf-8')
        except Exception as e:
            st.error(f"Error extracting text from TXT: {str(e)}")
            return ""
    
    @classmethod
    def process_file(cls, uploaded_file) -> Tuple[str, Dict]:
        """Process uploaded file and extract text with metadata"""
        file_content = uploaded_file.read()
        file_type = uploaded_file.type
        file_size = len(file_content)
        
        metadata = {
            'filename': uploaded_file.name,
            'file_type': file_type,
            'file_size': file_size,
            'upload_date': datetime.now().isoformat(),
            'file_hash': hashlib.md5(file_content).hexdigest()
        }
        
        text = ""
        if file_type == "application/pdf":
            text = cls.extract_text_from_pdf(file_content)
        elif file_type in ["application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/msword"]:
            text = cls.extract_text_from_docx(file_content)
        elif file_type == "text/plain":
            text = cls.extract_text_from_txt(file_content)
        else:
            st.error(f"Unsupported file type: {file_type}")
            return "", metadata
        
        return text, metadata

class EmbeddingManager:
    """Handle document embeddings and similarity search"""
    
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        self.metadata = []
        self.load_index()
    
    def load_index(self):
        """Load existing FAISS index and metadata"""
        try:
            if os.path.exists('document_index.faiss') and os.path.exists('metadata.json'):
                self.index = faiss.read_index('document_index.faiss')
                with open('metadata.json', 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.documents = data.get('documents', [])
                    self.metadata = data.get('metadata', [])
        except Exception as e:
            st.error(f"Error loading index: {str(e)}")
            self.initialize_empty_index()
    
    def initialize_empty_index(self):
        """Initialize empty FAISS index"""
        dimension = 384  # MiniLM-L6-v2 embedding dimension
        self.index = faiss.IndexFlatIP(dimension)
        self.documents = []
        self.metadata = []
    
    def add_document(self, text: str, metadata: Dict, confluence_page_id: str = None):
        """Add document to the index"""
        try:
            # Split text into chunks
            chunks = self.split_text(text, chunk_size=500, overlap=50)
            
            for i, chunk in enumerate(chunks):
                if chunk.strip():
                    embedding = self.model.encode([chunk])
                    
                    # Normalize for cosine similarity
                    faiss.normalize_L2(embedding)
                    
                    # Add to index
                    if self.index is None:
                        self.initialize_empty_index()
                    
                    self.index.add(embedding.astype('float32'))
                    
                    # Store metadata
                    chunk_metadata = metadata.copy()
                    chunk_metadata.update({
                        'chunk_id': i,
                        'confluence_page_id': confluence_page_id,
                        'document_id': metadata.get('file_hash', str(uuid.uuid4()))
                    })
                    
                    self.documents.append(chunk)
                    self.metadata.append(chunk_metadata)
            
            self.save_index()
            
        except Exception as e:
            st.error(f"Error adding document to index: {str(e)}")
    
    def split_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Split text into overlapping chunks"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            chunks.append(chunk)
            
            if i + chunk_size >= len(words):
                break
        
        return chunks
    
    def search(self, query: str, k: int = 5, threshold: float = 0.7) -> List[Dict]:
        """Search for similar documents"""
        try:
            if self.index is None or self.index.ntotal == 0:
                return []
            
            # Encode query
            query_embedding = self.model.encode([query])
            faiss.normalize_L2(query_embedding)
            
            # Search
            scores, indices = self.index.search(query_embedding.astype('float32'), k)
            
            results = []
            for i, (score, idx) in enumerate(zip(scores[0], indices[0])):
                if score >= threshold and idx < len(self.documents):
                    results.append({
                        'text': self.documents[idx],
                        'metadata': self.metadata[idx],
                        'score': float(score),
                        'rank': i + 1
                    })
            
            return results
            
        except Exception as e:
            st.error(f"Error searching documents: {str(e)}")
            return []
    
    def delete_document(self, document_id: str):
        """Remove document from index"""
        try:
            # Find indices to remove
            indices_to_remove = []
            for i, meta in enumerate(self.metadata):
                if meta.get('document_id') == document_id:
                    indices_to_remove.append(i)
            
            # Remove in reverse order to maintain indices
            for idx in reversed(indices_to_remove):
                del self.documents[idx]
                del self.metadata[idx]
            
            # Rebuild index
            if self.documents:
                embeddings = self.model.encode(self.documents)
                faiss.normalize_L2(embeddings)
                
                self.initialize_empty_index()
                self.index.add(embeddings.astype('float32'))
            else:
                self.initialize_empty_index()
            
            self.save_index()
            
        except Exception as e:
            st.error(f"Error deleting document: {str(e)}")
    
    def save_index(self):
        """Save FAISS index and metadata"""
        try:
            if self.index is not None:
                faiss.write_index(self.index, 'document_index.faiss')
            
            with open('metadata.json', 'w', encoding='utf-8') as f:
                json.dump({
                    'documents': self.documents,
                    'metadata': self.metadata
                }, f, ensure_ascii=False, indent=2)
                
        except Exception as e:
            st.error(f"Error saving index: {str(e)}")
    
    def get_document_stats(self) -> Dict:
        """Get statistics about indexed documents"""
        if not self.metadata:
            return {}
        
        stats = {
            'total_documents': len(set([meta.get('document_id') for meta in self.metadata])),
            'total_chunks': len(self.documents),
            'file_types': {},
            'upload_dates': []
        }
        
        for meta in self.metadata:
            file_type = meta.get('file_type', 'Unknown')
            stats['file_types'][file_type] = stats['file_types'].get(file_type, 0) + 1
            
            upload_date = meta.get('upload_date')
            if upload_date:
                stats['upload_dates'].append(upload_date)
        
        return stats

class AIAssistant:
    """Handle AI responses and document summarization"""
    
    def __init__(self):
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(GEMINI_MODEL)
    
    def generate_answer(self, query: str, context: List[Dict] = None) -> Tuple[str, bool]:
        """Generate answer based on context or general knowledge"""
        is_document_based = bool(context and len(context) > 0)
        
        if is_document_based:
            # Create context from search results
            context_text = "\n\n".join([
                f"Document: {result['metadata'].get('filename', 'Unknown')}\n"
                f"Content: {result['text']}"
                for result in context[:3]  # Use top 3 results
            ])
            
            prompt = f"""
            Based on the following document content, answer the user's question. 
            If the answer is not clearly found in the documents, say so explicitly.
            
            Context from documents:
            {context_text}
            
            Question: {query}
              Answer:
            """
        else:
            prompt = f"""
            The user asked: {query}
            
            No relevant information was found in the uploaded documents.
            Please provide a helpful general answer, but clearly indicate that this 
            information is not from the user's documents.
            
            Answer:
            """
        
        try:
            response = self.model.generate_content(prompt)
            answer = response.text.strip()
            return answer, is_document_based
            
        except Exception as e:
            st.error(f"Error generating AI response: {str(e)}")
            return "Sorry, I couldn't generate a response at this time.", False
    
    def summarize_document(self, text: str, filename: str) -> str:
        """Generate document summary"""
        try:
            prompt = f"""
            Please provide a concise summary of the following document:
            
            Document: {filename}
            Content: {text[:3000]}...
            
            Summary should include:
            - Main topics discussed
            - Key points
            - Important conclusions or action items
              Summary:
            """
            
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            st.error(f"Error generating summary: {str(e)}")
            return "Could not generate summary."

def initialize_session_state():
    """Initialize Streamlit session state"""
    if 'embedding_manager' not in st.session_state:
        st.session_state.embedding_manager = EmbeddingManager()
    
    if 'confluence_manager' not in st.session_state:
        st.session_state.confluence_manager = ConfluenceManager()
    
    if 'ai_assistant' not in st.session_state:
        st.session_state.ai_assistant = AIAssistant()
    
    if 'uploaded_files' not in st.session_state:
        st.session_state.uploaded_files = []

def main():
    st.set_page_config(
        page_title="AI Documentation Assistant",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Custom CSS
    st.markdown("""
    <style>
        .main-header {
            text-align: center;
            color: #2E86AB;
            margin-bottom: 2rem;
        }
        .upload-section {
            background-color: #f8f9fa;
            padding: 1.5rem;
            border-radius: 10px;
            border: 2px dashed #dee2e6;
            margin-bottom: 1rem;
        }
        .query-section {
            background-color: #fff;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .document-item {
            background-color: #f8f9fa;
            padding: 1rem;
            border-radius: 5px;
            margin-bottom: 0.5rem;
            border-left: 4px solid #007bff;
        }
        .answer-box {
            background-color: #e8f5e8;
            padding: 1rem;
            border-radius: 5px;
            border-left: 4px solid #28a745;
        }
        .ai-answer-box {
            background-color: #fff3cd;
            padding: 1rem;
            border-radius: 5px;
            border-left: 4px solid #ffc107;
        }
        .metric-card {
            background-color: #fff;
            padding: 1rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            text-align: center;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-header">📚 AI-Powered Documentation Assistant</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #6c757d;">Upload, manage, and query documents with AI-powered search and Confluence integration</p>', unsafe_allow_html=True)
    
    # Navigation
    selected = option_menu(
        menu_title=None,
        options=["📤 Upload & Manage", "❓ Ask Questions", "📊 Analytics", "⚙️ Settings"],
        icons=["cloud-upload", "question-circle", "bar-chart", "gear"],
        menu_icon="cast",
        default_index=0,
        orientation="horizontal",
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "#2E86AB", "font-size": "18px"},
            "nav-link": {"font-size": "16px", "text-align": "center", "margin": "0px", "--hover-color": "#eee"},
            "nav-link-selected": {"background-color": "#2E86AB"},
        }
    )
    
    if selected == "📤 Upload & Manage":
        upload_and_manage_page()
    elif selected == "❓ Ask Questions":
        ask_questions_page()
    elif selected == "📊 Analytics":
        analytics_page()
    elif selected == "⚙️ Settings":
        settings_page()

def upload_and_manage_page():
    """Upload and manage documents page"""
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="upload-section">', unsafe_allow_html=True)
        st.subheader("📤 Upload Documents")
        
        uploaded_files = st.file_uploader(
            "Choose files to upload",
            type=['pdf', 'docx', 'txt'],
            accept_multiple_files=True,
            help="Supported formats: PDF, DOCX, TXT"
        )
        
        if uploaded_files:
            for uploaded_file in uploaded_files:
                if st.button(f"Upload {uploaded_file.name}", key=f"upload_{uploaded_file.name}"):
                    with st.spinner(f"Processing {uploaded_file.name}..."):
                        # Process file
                        text, metadata = DocumentProcessor.process_file(uploaded_file)
                        
                        if text:
                            # Create Confluence page
                            confluence_page_id = st.session_state.confluence_manager.create_document_page(
                                title=f"Document: {uploaded_file.name}",
                                content=text,
                                metadata=metadata
                            )
                            
                            if confluence_page_id:
                                metadata['confluence_page_id'] = confluence_page_id
                                
                                # Add to embedding index
                                st.session_state.embedding_manager.add_document(
                                    text, metadata, confluence_page_id
                                )
                                
                                # Generate summary
                                summary = st.session_state.ai_assistant.summarize_document(text, uploaded_file.name)
                                metadata['summary'] = summary
                                
                                # Add to session state
                                st.session_state.uploaded_files.append(metadata)
                                
                                st.success(f"✅ {uploaded_file.name} uploaded successfully!")
                                st.info(f"📄 **Summary:** {summary}")
                            else:
                                st.error(f"Failed to upload {uploaded_file.name} to Confluence")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.subheader("📋 Uploaded Documents")
        
        # Get unique documents from embedding manager
        stats = st.session_state.embedding_manager.get_document_stats()
        
        if stats:
            st.info(f"📊 Total Documents: {stats.get('total_documents', 0)} | Total Chunks: {stats.get('total_chunks', 0)}")
        
        # Display documents
        unique_docs = {}
        for meta in st.session_state.embedding_manager.metadata:
            doc_id = meta.get('document_id')
            if doc_id and doc_id not in unique_docs:
                unique_docs[doc_id] = meta
        
        for doc_id, meta in unique_docs.items():
            st.markdown('<div class="document-item">', unsafe_allow_html=True)
            
            col_info, col_delete = st.columns([4, 1])
            
            with col_info:
                st.write(f"**📄 {meta.get('filename', 'Unknown')}**")
                st.write(f"📅 {meta.get('upload_date', 'Unknown')[:10]}")
                st.write(f"📊 {meta.get('file_type', 'Unknown')}")
                
                if meta.get('confluence_page_id'):
                    confluence_url = f"{os.getenv('CONFLUENCE_URL')}/pages/{meta['confluence_page_id']}"
                    st.write(f"🔗 [View in Confluence]({confluence_url})")
            
            with col_delete:
                if st.button("🗑️", key=f"delete_{doc_id}", help="Delete document"):
                    with st.spinner("Deleting..."):
                        # Delete from Confluence
                        if meta.get('confluence_page_id'):
                            st.session_state.confluence_manager.delete_page(meta['confluence_page_id'])
                        
                        # Delete from embedding index
                        st.session_state.embedding_manager.delete_document(doc_id)
                        
                        st.success("Document deleted successfully!")
                        st.experimental_rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)

def ask_questions_page():
    """Ask questions page"""
    st.markdown('<div class="query-section">', unsafe_allow_html=True)
    st.subheader("❓ Ask Questions from Your Documents")
    
    # Query input
    query = st.text_area(
        "What would you like to know?",
        placeholder="Ask anything about your uploaded documents...",
        height=100
    )
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        search_mode = st.selectbox(
            "Search Mode",
            ["Search all documents", "Search specific files"],
            help="Choose whether to search across all uploaded documents or specific files"
        )
    
    with col2:
        similarity_threshold = st.slider(
            "Similarity Threshold",
            min_value=0.5,
            max_value=1.0,
            value=0.7,
            step=0.05,
            help="Higher values return more relevant but fewer results"
        )
    
    with col3:
        max_results = st.slider(
            "Max Results",
            min_value=1,
            max_value=10,
            value=5,
            help="Maximum number of search results to return"
        )
    
    if st.button("🔍 Search", type="primary"):
        if query:
            with st.spinner("Searching documents..."):
                # Search documents
                search_results = st.session_state.embedding_manager.search(
                    query, k=max_results, threshold=similarity_threshold
                )
                
                if search_results:
                    # Generate answer from documents
                    answer, is_document_based = st.session_state.ai_assistant.generate_answer(
                        query, search_results
                    )
                    
                    # Display answer
                    if is_document_based:
                        st.markdown('<div class="answer-box">', unsafe_allow_html=True)
                        st.markdown("### 📄 Answer from Documents")
                        st.write(answer)
                        st.markdown('</div>', unsafe_allow_html=True)
                    else:
                        st.markdown('<div class="ai-answer-box">', unsafe_allow_html=True)
                        st.markdown("### 🤖 AI-Generated Answer (Not from Documents)")
                        st.write(answer)
                        st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Display sources
                    st.subheader("📚 Sources")
                    for i, result in enumerate(search_results[:3]):
                        with st.expander(f"Source {i+1}: {result['metadata'].get('filename', 'Unknown')} (Score: {result['score']:.3f})"):
                            st.write(f"**Content:** {result['text'][:500]}...")
                            if result['metadata'].get('confluence_page_id'):
                                confluence_url = f"{os.getenv('CONFLUENCE_URL')}/pages/{result['metadata']['confluence_page_id']}"
                                st.write(f"🔗 [View in Confluence]({confluence_url})")
                
                else:
                    # No relevant documents found, generate AI answer
                    answer, _ = st.session_state.ai_assistant.generate_answer(query, None)
                    
                    st.markdown('<div class="ai-answer-box">', unsafe_allow_html=True)
                    st.markdown("### 🤖 AI-Generated Answer (No Relevant Documents Found)")
                    st.write(answer)
                    st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.warning("Please enter a question to search.")
    
    st.markdown('</div>', unsafe_allow_html=True)

def analytics_page():
    """Analytics and statistics page"""
    st.subheader("📊 Document Analytics")
    
    stats = st.session_state.embedding_manager.get_document_stats()
    
    if not stats:
        st.info("No documents uploaded yet. Go to Upload & Manage to add documents.")
        return
    
    # Overview metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Documents", stats.get('total_documents', 0))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Chunks", stats.get('total_chunks', 0))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("File Types", len(stats.get('file_types', {})))
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        avg_chunks = stats.get('total_chunks', 0) / max(stats.get('total_documents', 1), 1)
        st.metric("Avg Chunks/Doc", f"{avg_chunks:.1f}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📁 File Types Distribution")
        if stats.get('file_types'):
            file_types_df = pd.DataFrame(
                list(stats['file_types'].items()),
                columns=['File Type', 'Count']
            )
            fig = px.pie(file_types_df, values='Count', names='File Type')
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📅 Upload Timeline")
        if stats.get('upload_dates'):
            upload_dates = pd.to_datetime(stats['upload_dates'])
            upload_df = pd.DataFrame({
                'Date': upload_dates.dt.date,
                'Count': 1
            })
            daily_uploads = upload_df.groupby('Date').count().reset_index()
            
            fig = px.bar(daily_uploads, x='Date', y='Count', title="Documents Uploaded Over Time")
            st.plotly_chart(fig, use_container_width=True)
    
    # Document details table
    st.subheader("📋 Document Details")
    
    # Create detailed DataFrame
    doc_details = []
    unique_docs = {}
    
    for meta in st.session_state.embedding_manager.metadata:
        doc_id = meta.get('document_id')
        if doc_id and doc_id not in unique_docs:
            unique_docs[doc_id] = meta
            doc_details.append({
                'Filename': meta.get('filename', 'Unknown'),
                'File Type': meta.get('file_type', 'Unknown'),
                'Upload Date': meta.get('upload_date', 'Unknown')[:10],
                'File Size (KB)': round(meta.get('file_size', 0) / 1024, 2),
                'Confluence Page': 'Yes' if meta.get('confluence_page_id') else 'No'
            })
    
    if doc_details:
        df = pd.DataFrame(doc_details)
        st.dataframe(df, use_container_width=True)

def settings_page():
    """Settings and configuration page"""
    st.subheader("⚙️ Settings & Configuration")
    
    # API Configuration
    st.markdown("### 🔑 API Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.text_input("OpenAI API Key", value="***", type="password", disabled=True)
        st.text_input("Confluence URL", value=os.getenv('CONFLUENCE_URL', ''), disabled=True)
        st.text_input("Confluence Username", value=os.getenv('CONFLUENCE_USERNAME', ''), disabled=True)
    
    with col2:
        st.text_input("Confluence API Token", value="***", type="password", disabled=True)
        st.text_input("Confluence Space Key", value=os.getenv('CONFLUENCE_SPACE_KEY', ''), disabled=True)
        st.text_input("Parent Page ID", value=os.getenv('CONFLUENCE_PAGE_ID', ''), disabled=True)
    
    st.info("💡 To modify these settings, update your .env file and restart the application.")
    
    # Search Configuration
    st.markdown("### 🔍 Search Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        default_threshold = st.slider(
            "Default Similarity Threshold",
            min_value=0.5,
            max_value=1.0,
            value=0.7,
            step=0.05
        )
    
    with col2:
        default_max_results = st.slider(
            "Default Max Results",
            min_value=1,
            max_value=20,
            value=5
        )
    
    # System Information
    st.markdown("### 📊 System Information")
    
    system_info = {
        "Total Documents Indexed": st.session_state.embedding_manager.get_document_stats().get('total_documents', 0),
        "Total Text Chunks": st.session_state.embedding_manager.get_document_stats().get('total_chunks', 0),
        "Embedding Model": "all-MiniLM-L6-v2",
        "AI Model": "GPT-3.5-turbo",
        "Vector Database": "FAISS"
    }
    
    for key, value in system_info.items():
        col1, col2 = st.columns([1, 2])
        with col1:
            st.write(f"**{key}:**")
        with col2:
            st.write(value)
    
    # Data Management
    st.markdown("### 🗃️ Data Management")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Refresh Index", help="Refresh the document index"):
            st.session_state.embedding_manager.load_index()
            st.success("Index refreshed!")
    
    with col2:
        if st.button("💾 Backup Data", help="Create a backup of your data"):
            st.info("Backup functionality would be implemented here.")
    
    with col3:
        if st.button("🗑️ Clear All Data", help="Delete all uploaded documents"):
            if st.button("⚠️ Confirm Delete All", type="secondary"):
                # Clear embedding index
                st.session_state.embedding_manager.initialize_empty_index()
                st.session_state.embedding_manager.save_index()
                
                # Clear session state
                st.session_state.uploaded_files = []
                
                st.success("All data cleared!")
                st.experimental_rerun()

if __name__ == "__main__":
    main()
