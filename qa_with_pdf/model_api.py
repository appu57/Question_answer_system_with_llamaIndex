import os
from dotenv import load_dotenv
import sys

from llama_index.llms.gemini import Gemini
from IPython.display import Markdown, display
from llama_index.llms.groq import Groq  #Framework Wrapper
# from groq import Groq #Raw API Client Can it accept model= on init? No
from exceptions import Customexception
from logger import logging

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
def load_model():
    
    """
    Loads a Gemini-Pro model for natural language processing.

    Returns:
    - Gemini: An instance of the Gemini class initialized with the 'gemini-pro' model.
    """
    try:
        llm_model = Groq(model="llama-3.3-70b-versatile", api_key= GROQ_API_KEY)
        return llm_model
    except Exception as e:
        raise Customexception(e,sys)
        