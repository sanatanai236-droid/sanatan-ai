import chromadb
from chromadb.config import Settings

PERSIST_PATH = r"C:\Users\Admin\.gemini\antigravity\scratch\rag_project\sanatan_data"

client = chromadb.Client(
    Settings(
        persist_directory=PERSIST_PATH,
        anonymized_telemetry=False
    )
)

collections = client.list_collections()

print("Collections found:")
for c in collections:
    print("-", c.name)
