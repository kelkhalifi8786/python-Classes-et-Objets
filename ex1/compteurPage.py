# compteur_page.py
class CompteurPage:
    total_visites = 0  # attribut de classe

    def __init__(self, url: str):
        self.url = url            # attribut d'instance
        self.visites_par_page = 0
        CompteurPage.total_visites += 1

    def enregistrer_lecture(self):
        self.visites_par_page += 1
        CompteurPage.total_visites += 1

    def afficher_stats(self) -> str:
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"

