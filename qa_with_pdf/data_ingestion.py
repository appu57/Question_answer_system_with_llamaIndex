from llama_index.core import SimpleDirectoryReader
import sys
from exceptions import Customexception
from logger import logging
import tempfile
import os

def load_data(uploaded_file):
    """
    Load PDF documents from a specified directory.

    Parameters:
    - data (str): The path to the directory containing PDF files.

    Returns:
    - A list of loaded PDF documents. The specific type of documents may vary.
    """
    try:
        logging.info("data loading started...")
        if uploaded_file is None:
            return None
        
        ## Write binary stream to a temporary directory file path for reader ingestion Using with tempfile.TemporaryDirectory() as temp_dir: automatically deletes the file from disk the second your function finishes execution, keeping your deployment environment completely clean
        # with tempfile.TemporaryDirectory() as temp_dir:
        target_dir = "../data"
        os.makedirs(target_dir, exist_ok=True)
        file_path = os.path.join(target_dir, uploaded_file.name)
        with open(file_path, 'wb') as f:
            f.write(uploaded_file.getbuffer())
        loader = SimpleDirectoryReader(target_dir)
        documents=loader.load_data()
        logging.info("data loading completed...")
        return documents
    except Exception as e:
        logging.info("exception in loading data...")
        raise Customexception(e,sys)



    