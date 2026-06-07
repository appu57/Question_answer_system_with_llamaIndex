import streamlit as st
from qa_with_pdf.data_ingestion import load_data
from qa_with_pdf.embedding import download_groq_embedding
from qa_with_pdf.model_api import load_model

    
def main():
    st.set_page_config("QA with Documents")
    
    doc=st.file_uploader("Upload your document")
    
    st.header("QA with Documents(Information Retrieval)")

    user_question= st.text_input("Ask your question about your uploaded data")
    
    if st.button("submit & process"):
        if doc is not None and user_question:
            with st.spinner("Processing documents and computing vectors..."):
                document=load_data(doc)
                model=load_model()
                query_engine=download_groq_embedding(model,document)
                    
                response = query_engine.query(user_question)
                st.subheader("Answer:")
                st.write(response.response)
        elif not doc:
            st.warning("Please upload a file first!")
        elif not user_question:
            st.warning("Please input a query question!")       
                
if __name__=="__main__":
    main()             