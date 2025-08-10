import chromadb
from chromadb import Collection
import uuid


def init_chroma():
    client = chromadb.Client()

    collection = client.get_or_create_collection('pdf_data')

    return collection


def add_to_db(collection: Collection, doc_list):
    collection.add(
        ids=[str(uuid.uuid4()) for _ in doc_list],
        documents=doc_list
    )


def query_chroma(collection: Collection, query_texts: list[str], top_k=5):
    results = collection.query(
        query_texts=query_texts,
        n_results=top_k
    )
    response = ""
    for query_results in results['documents']:
        response = ("\n".join(query_results))

    return response
