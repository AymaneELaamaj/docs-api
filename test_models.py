import pytest
from pydantic import ValidationError

from models import Document


def test_document_valide():
    doc = Document(nom="Facture", type="pdf", statut="valide")
    assert doc.nom == "Facture"
    assert doc.statut == "valide"


def test_nom_vide_refuse():
    with pytest.raises(ValidationError):
        Document(nom="", type="pdf", statut="valide")


def test_statut_inconnu_refuse():
    with pytest.raises(ValidationError):
        Document(nom="Facture", type="pdf", statut="n_importe_quoi")


def test_nom_fait_uniquement_d_espaces_refuse():
    with pytest.raises(ValidationError):
        Document(nom="   ", type="pdf", statut="valide")