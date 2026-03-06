from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


class LongTermMemory:
    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        docs = [
            Document(page_content="Fever and cough may indicate flu. Drink warm fluids and rest."),
            Document(page_content="Headache may be caused by stress or dehydration. Drink water and rest."),
            Document(page_content="Stomach pain after eating may indicate indigestion."),
            Document(page_content="Regular exercise and healthy food improve overall health."),
            Document(page_content="If symptoms persist for more than 3 days, consult a doctor."),
        ]

        self.vectorstore = FAISS.from_documents(docs, self.embeddings)

    def search(self, query):
        results = self.vectorstore.similarity_search(query, k=2)
        context = "\n".join([doc.page_content for doc in results])
        return context
