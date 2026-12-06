def normaliser_nom_fichier(nom: str) -> str:
    return nom.lower().strip().replace(" ", "_").replace("-", "_")