from fichiers import normaliser_nom_fichier


def test_cas_normal():
    assert normaliser_nom_fichier("Facture Mars") == "facture_mars"


def test_supprime_espaces_debut_et_fin():
    assert normaliser_nom_fichier("  Rapport Annuel  ") == "rapport_annuel"


def test_met_en_minuscules():
    assert normaliser_nom_fichier("Document Important") == "document_important"


def test_remplace_les_tirets():
    assert normaliser_nom_fichier("Résumé-de-l'année") == "résumé_de_l'année"


def test_nom_vide():
    assert normaliser_nom_fichier("") == ""


def test_plusieurs_espaces_de_suite():
    assert normaliser_nom_fichier("Bon   de   livraison") == "bon___de___livraison"