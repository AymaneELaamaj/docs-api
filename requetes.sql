SELECT d.nom, t.label, d.statut
FROM documents d
JOIN document_types t ON d.type_id = t.id;

SELECT statut, COUNT(*) AS nombre
FROM documents
GROUP BY statut;

SELECT t.label, COUNT(*) AS nombre
FROM documents d
JOIN document_types t ON d.type_id = t.id
GROUP BY t.label;