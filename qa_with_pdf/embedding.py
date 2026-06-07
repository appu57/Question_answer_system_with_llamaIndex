from llama_index.core import VectorStoreIndex
from llama_index.core import ServiceContext
from llama_index.core import StorageContext, load_index_from_storage
from llama_index.embeddings.gemini import GeminiEmbedding

from qa_with_pdf.data_ingestion import load_data
from qa_with_pdf.model_api import load_model

import sys
from exceptions import Customexception
from logger import logging
from llama_index.core import Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding



def download_groq_embedding(model,document):
    """
    Downloads and initializes a Gemini Embedding model for vector embeddings.

    Returns:
    - VectorStoreIndex: An index of vector embeddings for efficient similarity queries.
    """
    try:
        logging.info("")
        local_embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
        Settings.embed_model = local_embed_model
        Settings.llm = model
        Settings.chunk_size = 800
        Settings.chunk_overlap = 20
        
        logging.info("")
        index = VectorStoreIndex.from_documents(document)
        index.storage_context.persist()
        
        logging.info("")
        query_engine = index.as_query_engine()
        return query_engine
    except Exception as e:
        raise Customexception(e,sys)