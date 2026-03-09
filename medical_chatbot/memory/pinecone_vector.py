import os
import uuid
from google import genai
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv

load_dotenv()

INDEX_NAME = 'medical-chatbot'

def init_pinecone():
    pc = Pinecone(api_key=os.getenv('PINECONE_API_KEY'))
    existing_indexes = [index_info["name"] for index_info in pc.list_indexes()]
    if INDEX_NAME not in existing_indexes:
        pc.create_index(
            name=INDEX_NAME,
            dimension=768, # Dimension for text-embedding-004
            metric='cosine',
            spec=ServerlessSpec(
                cloud='aws',
                region='us-east-1' # Default region for free tier often
            )
        )
    return pc.Index(INDEX_NAME)

def get_embedding(text: str) -> list[float]:
    client = genai.Client()
    response = client.models.embed_content(
        model='text-embedding-004',
        contents=text
    )
    return response.embeddings[0].values

def insert_medicines_vectors(medicines: list, prescription_id: int) -> list[str]:
    index = init_pinecone()
    vectors = []
    vector_ids = []
    
    for med in medicines:
        name = med.get('name', '')
        dose = med.get('dose', '')
        frequency = med.get('frequency', '')
        
        text_representation = f"Medicine: {name}, Dose: {dose}, Frequency: {frequency}"
        embedding = get_embedding(text_representation)
        
        vector_id = str(uuid.uuid4())
        vector_ids.append(vector_id)
        
        vectors.append({
            "id": vector_id,
            "values": embedding,
            "metadata": {
                "name": name,
                "dose": dose,
                "frequency": frequency,
                "prescription_id": prescription_id
            }
        })
        
    if vectors:
        index.upsert(vectors=vectors)
        
    return vector_ids

def query_medicines(query_str: str, top_k: int = 5) -> list:
    index = init_pinecone()
    query_embedding = get_embedding(query_str)
    
    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )
    
    return [match['metadata'] for match in results['matches']]
