from langchain_community.vectorstores import Chroma

def create_vector_db(chunks, embeddings):

    vector_db = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="vector_db"
    )

    return vector_db