from fastapi import FastAPI, HTTPException

from db import get_connection
from models import Document

app = FastAPI()


@app.post("/documents", status_code=201)
def creer_document(doc: Document):
    with get_connection() as conn:
        type_row = conn.execute(
            "SELECT id FROM document_types WHERE label = %s", (doc.type,)
        ).fetchone()
        if type_row is None:
            raise HTTPException(status_code=422, detail="Type inconnu")
        ligne = conn.execute(
            "INSERT INTO documents (nom, type_id, statut) VALUES (%s, %s, %s) RETURNING id",
            (doc.nom, type_row["id"], doc.statut),
        ).fetchone()
    return {"id": ligne["id"], **doc.model_dump()}


@app.get("/documents/{doc_id}")
def lire_document(doc_id: int):
    with get_connection() as conn:
        ligne = conn.execute(
            """SELECT d.id, d.nom, t.label AS type, d.statut
               FROM documents d JOIN document_types t ON d.type_id = t.id
               WHERE d.id = %s""",
            (doc_id,),
        ).fetchone()
    if ligne is None:
        raise HTTPException(status_code=404, detail="Document introuvable")
    return ligne