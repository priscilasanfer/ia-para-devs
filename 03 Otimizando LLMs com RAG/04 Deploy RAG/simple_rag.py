import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader

from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
import json

OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]

# 1. Modelos (Atualizado para gpt-4o-mini)
embedding_model = OpenAIEmbeddings()
llm = ChatOpenAI(model="gpt-4o-mini", max_tokens=200)

def load_data():
    # 1. Carrega PDF
    pdf_link = "marco_legal_da_ia.pdf"
    loader = PyPDFLoader(pdf_link, extract_images=False)
    pages = loader.load_and_split()

    # 2. Split em chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=20,
        length_function=len,
        add_start_index=True,
    )
    chunks = text_splitter.split_documents(pages)

    # 3. Salvar no VectorDb Chroma (db.persist() não é mais necessário nas versões novas)
    vectordb = Chroma.from_documents(chunks, embedding=embedding_model)

    # 4. Criar Retriever e ja retorna
    return vectordb.as_retriever(search_kwargs={"k": 3})


def get_relevant_documents(question):
    retriever = load_data()
    return retriever.invoke(question)

# 7. Função de busca atualizada
def ask(question, llm):
    TEMPLATE = """
    Você é um especialista em legislação e tecnológia. Responda a pergunta abaixo utilizando o contexto informado.
    
    Contexto: {context}
    
    Pergunta: {question}
    """

    prompt = PromptTemplate(input_variables=["context", "question"], template=TEMPLATE)

    sequence = RunnableSequence(prompt | llm)
    context = get_relevant_documents(question)

    return sequence.invoke({'context': context, 'question': question})


def lambda_handler(event, context):
    body = json.loads(event.get("body", {}))
    query = body.get("question")

    response = ask(query, llm).content

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "message": "Tarefa Concluída com sucesso!",
            "details": response,
        }),
    }
