from fastapi import FastAPI, HTTPException

from models import Document

app = FastAPI()

# Stockage temporaire en mémoire : {id: Document}. Remplacé par PostgreSQL à l'heure 5.
documents: dict[int, Document] = {}


@app.post("/documents", status_code=201)
def creer_document(doc: Document):
    doc_id = len(documents) + 1
    documents[doc_id] = doc
    return {"id": doc_id, **doc.model_dump()}


@app.get("/documents/{doc_id}")
def lire_document(doc_id: int):
    if doc_id not in documents:
        raise HTTPException(status_code=404, detail="Document introuvable")
    return {"id": doc_id, **documents[doc_id].model_dump()}