INSERT INTO document_types (label) VALUES ('facture'), ('bon_livraison'), ('rapport');

INSERT INTO documents (nom, type_id, statut) VALUES
    ('Facture mars', 1, 'valide'),
    ('Facture avril', 1, 'brouillon'),
    ('Bon de livraison 001', 2, 'valide'),
    ('Bon de livraison 002', 2, 'en_revision'),
    ('Rapport annuel', 3, 'brouillon');