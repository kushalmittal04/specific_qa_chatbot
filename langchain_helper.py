from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

env_path = r'I:\GenrativeAI_LLM_models\TopicRelatedSearchTool\CodebasicsQandAProject\.env'
load_dotenv(env_path)
api_key = os.environ["GOOGLE_API_KEY"]

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=api_key,
    temperature=0.1
)

instruct_embeddings = HuggingFaceEmbeddings(model_name="hkunlp/instructor-large")
vector_db_file_path = "./chroma_langchain_db"

def create_vector_db():
    loader = CSVLoader(
        file_path='codebasics_faqs_with_ans.csv'
    )
    data = loader.load()
    vectordb = Chroma.from_documents(
        documents=data,
        embedding=instruct_embeddings,
        persist_directory=vector_db_file_path,
    )

def get_qa_chain():
    vectordb = Chroma(
        embedding_function=instruct_embeddings,
        persist_directory=vector_db_file_path
    )
    retriever = vectordb.as_retriever(score_threshold = 0.7)

    prompt_template = """
        Given the following context and a question, generate an answer based on this context only.
        In the answer try to provide as much text as possible from "response" section in the source document context without making much changes.
        If the answer is not found in the context, kindly state "I don't know." Don't try to make up an answer.
        CONTEXT: {context}
        QUESTION: {question}
    """

    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    chain_type_kwargs = {"prompt": PROMPT}

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        input_key="query",
        return_source_documents=True,
        chain_type_kwargs=chain_type_kwargs
    )

    return chain


if __name__ == "__main__":
    # To creating a local vector database
    create_vector_db()

    # chain = get_qa_chain()
    # print(chain.invoke("Do you provide Internship? Do you have EMI options?"))
