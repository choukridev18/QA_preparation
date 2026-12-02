from playwright.sync_api import Page


class AnnouncementsPage:
    """
    Page Object pour le mur d'annonces internes.
    URL : http://127.0.0.1:5001/
    """

    URL = "http://127.0.0.1:5001/"

    def __init__(self, page: Page):
        self.page = page

    # ----------------------------------------------------------
    # TODO 1 — Ouvrir la page des annonces
    # ----------------------------------------------------------
    def navigate(self) -> None:
        self.page.goto(self.URL)

    # ----------------------------------------------------------
    # TODO 2 — Remplir le formulaire de publication
    # ----------------------------------------------------------
    # Entrée : title, category ("rh" | "it" | "general"), body
    # ----------------------------------------------------------
    def publish(self, title: str, category: str, body: str) -> None:
        self.page.get_by_label("Titre de l'annonce").fill(title)
        self.page.locator("#category").select_option(category)
        self.page.get_by_label("Message").fill(body)
        self.page.get_by_role("button", name="Publier").click()

    # ----------------------------------------------------------
    # TODO 3 — Lire le message de succès
    # ----------------------------------------------------------
    # Sortie : ex. "Annonce publiée avec succès." ou "" si absent
    # ----------------------------------------------------------
    def get_success_message(self) -> str:
        message = self.page.locator("#success-message")
        if message.count() == 0:
            return ""
        return message.inner_text()

    # ----------------------------------------------------------
    # TODO 4 — Lire les titres visibles dans la liste
    # ----------------------------------------------------------
    # Sortie : liste de str
    # ----------------------------------------------------------
    def get_announcement_titles(self) -> list[str]:
        return self.page.locator(
            "#announcement-list li .announcement-title"
        ).all_inner_texts()

    # ----------------------------------------------------------
    # TODO 5 — Appliquer un filtre catégorie via la navigation
    # ----------------------------------------------------------
    # Entrée : "toutes" | "RH" | "IT" | "Général" (libellés des liens)
    # ----------------------------------------------------------
    def filter_by_category(self, label: str) -> None:
        self.page.locator(".filters").get_by_role("link", name=label).click()

    # ----------------------------------------------------------
    # TODO 6 — Lire le compteur « X annonce(s) affichée(s) »
    # ----------------------------------------------------------
    def get_displayed_count_text(self) -> str:
        return self.page.locator("#announcement-count").inner_text()

    # ----------------------------------------------------------
    # TODO 7 — Message quand la liste filtrée est vide
    # ----------------------------------------------------------
    def get_empty_filter_message(self) -> str:
        return self.page.locator("#empty-state").inner_text()

    def get_show_name_category(self) -> str:
        return self.page.locator(
            "#announcement-list li .announcement-category"
        ).inner_text()
