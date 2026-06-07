Supported Groq models include
# Supported models include: "llama3-8b-8192"(decommisioned), "llama3-70b-8192"(decommisioned), "llama-3.3-70b-versatile","mixtral-8x7b-32768"
uv add -r requirements.txt --python-version 3.13
**#########################################################################**
1. input_token_limit=1048576 (The Context Window)
This is your maximum input ceiling. It means the model can process up to 1,048,576 tokens in a single prompt.

What it looks like in reality: Since 1 token is roughly 0.75 words, this equals roughly 750,000 to 800,000 words.

What you can fit into it: You can upload an entire million-line codebase, roughly 1 hour of video, 10 to 12 hours of audio, or about 15 large textbooks simultaneously, and the model will look across all of it instantly.

2. output_token_limit=65536 (The Generation Cap)
This is your maximum response ceiling. It means the absolute longest response the model can generate in a single turn is 65,536 tokens.

What it looks like in reality: This equals roughly 48,000 to 50,000 words of text generation.

Why this matters: Most standard large language models (like GPT-4o or Llama 3) cut off their outputs around 2,048 or 4,096 tokens, forcing you to constantly click "Continue generating". A 65k output limit allows the model to write an entire short novel, massive documentation files, or exhaustive code structures without cutting off mid-sentence.

If you are running models locally (using systems like your fine_tuning.py pipeline with llama.cpp or Ollama), you should never set your context keys (num_ctx) this high unless you have massive enterprise infrastructure.

**Processing a 1-million token input requires hundreds of gigabytes of VRAM just to hold the KV-Cache (the model's short-term memory of the conversation) and will cause severe processing delays (Time-to-First-Token) on standard hardware.**
Framework Tug-of-War (groq package): Stable versions of langchain-groq strictly enforce an older underlying SDK version constraint (groq < 1.0.0). However, modern versions of llama-index-llms-groq and the raw groq declaration try to pull down the newest version of the SDK (groq >= 1.x.x). Because a package cannot be both greater than and less than version 1.0.0 simultaneously, uv aborts.








**#########################################################################**
**LlamaIndex is the framework for Context-Augmented LLM Applications**
LlamaIndex imposes no restriction on how you use LLMs. You can use LLMs as auto-complete, chatbots, agents, and more. It just makes using them easier. We provide tools like:

**Data connectors** ingest your existing data from their native source and format. These could be APIs, PDFs, SQL, and (much) more.

**Data indexes**structure your data in intermediate representations that are easy and performant for LLMs to consume.

**Engines** provide natural language access to your data. For example:
    Query engines are powerful interfaces for question-answering (e.g. a RAG flow).
    Chat engines are conversational interfaces for multi-message, “back and forth” interactions with your data.

**Agents** are LLM-powered knowledge workers augmented by tools, from simple helper functions to API integrations and more.

**Observability/Evaluation** integrations that enable you to rigorously experiment, evaluate, and monitor your app in a virtuous cycle.
Workflows allow you to combine all of the above into an event-driven system far more flexible than other, graph-based approaches

https://developers.llamaindex.ai/python/framework/#use-cases VERY IMPORTANT
https://developers.llamaindex.ai/python/framework/use_cases/q_and_a/ REFER THE LINKS AT THE BOTTOM
https://developers.llamaindex.ai/python/examples/workflow/corrective_rag_pack/ CORRECTIVE RAG WITH LLAMA INDEX MOST IMPORTANT
https://developers.llamaindex.ai/python/framework/use_cases/fine_tuning/#fine-tuning-llama-2-for-better-text-to-sql  finetune Llama 2 on a text-to-SQL dataset
https://developers.llamaindex.ai/python/framework/use_cases/fine_tuning/#fine-tuning-cross-encoders-for-re-ranking finetune cross encoder

I’m more advanced and want to build a custom RAG workflow: Use LlamaIndex workflows to compose advanced, agentic RAG pipelines, like this Corrective RAG workflow.

**#########################################################################**
index = VectorStoreIndex.from_documents(documents)

if you just write index = VectorStoreIndex.from_documents(documents), LlamaIndex stores all those vectors temporarily in your computer's local RAM (In-Memory). If you close your script or notebook, the vectors vanish.
To save them permanently to Chroma or Pinecone, you use the exact same line of code, but you pass a storage_context modifier to point it to your database.

**VectorStore internal implementation**
Step 1: The Splitting Phase (Creating "Nodes")
An LLM cannot read a 100-page PDF all at once due to context window limits, and embedding an entire book into a single vector dilutes the meaning.
LlamaIndex deploys a component called a NodeParser (specifically a SentenceSplitter by default).
It slices your documents into smaller chunks based on your configurations (e.g., chunk_size=800 tokens).
It ensures a tiny overlap (e.g., chunk_overlap=20 tokens) between chunks so that sentences cut off at the edge of a boundary don't lose their contextual meaning.
In LlamaIndex, these individual text slices are formally called Nodes.

Step 2: Metadata Inheritance & Mapping
LlamaIndex doesn't just cut up text blindly; it preserves the lineage of the data. Every child Node automatically inherits critical information from its parent document:
File Details: File name, file path, creation date, and absolute page numbers.
Structural Relationships: Each node secretly remembers its immediate neighbors. Node #2 explicitly tracks pointers saying: "I am preceded by Node #1, and followed by Node #3." This allows an LLM to look backwards or forwards for context during a live chat.

Step 3: The Vector Generation (Embedding)
This is where your API keys or local models do the heavy lifting:
LlamaIndex takes the clean text string from Node #1 and passes it directly to your configured embedding model (like text-embedding-005).
The embedding model translates that human text into an array of floating-point numbers (a vector) representing its semantic concept.
It repeats this exact API request for Node #2, Node #3, and so on, until every block of text has an associated vector signature.

Step 4: Index Construction & Storage
Finally, it aggregates the raw texts, inherited metadata, structural pointers, and generated vector math arrays into a unified object structure:
The Index Store: Tracks the nodes and their metadata structures.
The Vector Store: Automatically maps the math arrays into a vector space dictionary.
By default, it stores this index structure inside your active system RAM (In-Memory). When you execute index.storage_context.persist(), it flushes this entire internal data structure directly onto your hard drive as serialized .json files so it can be reloaded instantly without needing to rebuild or pay for re-embedding your data.

**CODE**
import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext, VectorStoreIndex
# Create a local Chroma database file on your hard drive
db = chromadb.PersistentClient(path="./chroma_db")
chroma_collection = db.get_or_create_collection("my_rag_collection")
# Tell LlamaIndex to route vectors to Chroma
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
storage_context = StorageContext.from_defaults(vector_store=vector_store)
# 🚀 The exact same line, but routing directly to Chroma storage!
index = VectorStoreIndex.from_documents(documents, storage_context=storage_context)


**Difference between "from groq import Groq" and      "from llama_index.llms.groq import Groq"  MOST IMPORTANT**

When you import from groq import Groq and try to write Groq(model="..."), Python raises a TypeError: __init__() got an unexpected keyword argument 'model'.
Reason 1: The Raw Groq Client doesn't have a model parameter
The raw groq library is just a utility package to handle your network authentication, connection pooling, and base requests. When you initialize it, it only accepts configuration variables for the network client—like your API keys, base URLs, timeout intervals, or retry counts.

from groq import Groq
# ❌ WRONG: The base client initialization knows nothing about specific models.
client = Groq(model="llama-3.3-70b-versatile") 
# ✅ CORRECT: The raw client only accepts connection configurations here
client = Groq(api_key="gsk_...", timeout=60.0) 
# You define the model much later, only when explicitly making a request:
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile", # 👈 Passed during request execution, not setup
    messages=[{"role": "user", "content": "Hi!"}]
)

Reason 2: LlamaIndex requires its own interface objects
LlamaIndex cannot read raw HTTP API clients. Behind the scenes, when you run commands like VectorStoreIndex.from_documents(), LlamaIndex expects an object that inherits from its internal framework standard abstract class (LLM).

This interface forces the object to have dedicated orchestration methods that LlamaIndex calls automatically, such as:
.complete() (for raw prompt generations)
.chat() (for managing conversation histories)
.astream_chat() (for handling background asynchronous UI streaming tokens)
The raw Groq client doesn't contain any of these methods, so passing it to Settings.llm causes LlamaIndex to crash because it doesn't know how to talk to it.



**###########################################################################**
This RAG project don't have much boiler plate code like creating document loader, text splitter, embedding model, retriever, vectorstore, llm etc because llamaindex internally manages retrieval and generation using settings described exactly how LlamaIndex operates.

LlamaIndex is specifically built to abstract away the hundreds of lines of complex boilerplate code usually required to stitch text splitting, vector databases, and LLM orchestration together.

1. The Retrieval Stage (Handled by Settings.embed_model)When you pass your document to VectorStoreIndex.from_documents(document), LlamaIndex checks your global Settings.It sees Settings.text_splitter (or your configured chunk_size and chunk_overlap) and slices the document into text chunks automatically.It passes those chunks to Settings.embed_model (your local HuggingFace BAAI/bge-small-en-v1.5 model) to turn them into math vectors.When a user type a question and clicks "Query", the engine automatically translates the question into a vector using that same embedding model, searches its vector database, and pulls out the top $K$ most relevant matches (defaults to similarity_top_k=2 or 3).

2. The Generation Stage (Handled by Settings.llm)Once LlamaIndex has retrieved the relevant text fragments from your document, it doesn't just hand them to you. It takes over the orchestration:It formats an internal prompt template under the hood that looks roughly like this:“Context information is below. Given the context information and not prior knowledge, answer the query: [User Question]”It injects the retrieved document slices directly into that prompt template.It feeds the final prompt packet straight to Settings.llm (your Groq instance wrapping llama-3.3-70b-versatile).Groq processes the text context and outputs a clean, synthesized natural language answer, which you read via response.response.