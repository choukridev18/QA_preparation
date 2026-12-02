from playwright.sync_api import Page, expect
from pages.announcements_page import AnnouncementsPage


def test_publish_shows_success_and_list(page: Page):
    """Publication RH : message de succès + titre dans la liste."""
    board = AnnouncementsPage(page)
    board.navigate()
    board.publish(
        "Réunion équipe",
        "rh",
        "Mercredi 10h en salle B.",
    )
    assert board.get_success_message() == "Annonce publiée avec succès."
    titles = board.get_announcement_titles()
    assert "Réunion équipe" in titles


def test_filter_rh_hides_other_categories(page: Page):
    """Après 2 annonces (RH + IT), filtre RH : une seule ligne."""
    board = AnnouncementsPage(page)
    board.navigate()
    board.publish("Congés", "rh", "Calendrier mis à jour.")
    board.publish("Maintenance", "it", "Serveur ce soir.")
    board.filter_by_category("RH")
    expect(page.locator("#announcement-count")).to_contain_text("1 annonce")
    titles = board.get_announcement_titles()
    assert titles == ["Congés"]
    assert "Maintenance" not in titles


def test_filter_with_no_match_shows_empty_state(page: Page):
    """Une annonce IT : filtre Général → état vide."""
    board = AnnouncementsPage(page)
    board.navigate()
    board.publish("Hotfix", "it", "Déploiement prévu.")
    board.filter_by_category("Général")
    assert board.get_displayed_count_text() == "0 annonce(s) affichée(s)"
    assert board.get_empty_filter_message() == "Aucune annonce pour ce filtre."


def test_filter_toutes_shows_all_announcements(page: Page):
    """Filtre RH puis Toutes : les deux annonces réapparaissent."""
    board = AnnouncementsPage(page)
    board.navigate()
    board.publish("demande", "it", "formation")
    board.publish("vacance", "rh", "3 semaines")
    board.filter_by_category("RH")
    assert board.get_displayed_count_text() == "1 annonce(s) affichée(s)"
    assert board.get_announcement_titles() == ["vacance"]
    board.filter_by_category("Toutes")
    assert board.get_displayed_count_text() == "2 annonce(s) affichée(s)"
    assert board.get_announcement_titles() == ["demande", "vacance"]


def test_announcement_shows_category_label(page: Page):
    board = AnnouncementsPage(page)
    board.navigate()
    board.publish("vacance", "rh", "3 semaines")
    assert board.get_show_name_category() == "Catégorie : RH"
