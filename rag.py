import hashlib
import json
from pathlib import Path
from chromadb import PersistentClient
from chromadb.config import Settings
from chromadb.utils.embedding_functions.onnx_mini_lm_l6_v2 import ONNXMiniLM_L6_V2


class VectorIndex:
    def __init__(self, docs, path):
        self.encoder = ONNXMiniLM_L6_V2()
        self.client = PersistentClient(path=str(Path(path)), settings=Settings(anonymized_telemetry=False))
        version = hashlib.sha256(json.dumps(docs, sort_keys=True).encode()).hexdigest()[:16]
        self.collection = self.client.get_or_create_collection(
            name='iot-minilm-' + version, embedding_function=None,
            metadata={'hnsw:space': 'cosine'})
        if self.collection.count() != len(docs):
            texts = [f"{d['title']} {d['tags']} {d['text']}" for d in docs]
            self.collection.upsert(
                ids=[str(i) for i in range(len(docs))],
                embeddings=self.encode(texts), documents=[d['text'] for d in docs],
                metadatas=[{'url': d['url'], 'title': d['title']} for d in docs])
        if self.collection.count() != len(docs):
            raise RuntimeError('Indeks ChromaDB belum lengkap.')

    def encode(self, texts):
        return [list(map(float, row)) for row in self.encoder(texts)]

    def search(self, question, count):
        result = self.collection.query(query_embeddings=self.encode([question]),
                                       n_results=count, include=['distances'])
        return {int(i): 1.0 - distance for i, distance in
                zip(result['ids'][0], result['distances'][0])}

