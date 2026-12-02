# Session Playwright — Annonces internes

## Contexte

Mur d’annonces **sur une page** : publier (titre, catégorie, message), voir la liste, filtrer par catégorie (liens Toutes / RH / IT / Général).
L’app Flask et le HTML sont prêts. Les tests appellent un **POM à compléter** dans `pages/announcements_page.py`.

## Lancer le serveur

```bash
cd app
python3 server.py
```

App : http://127.0.0.1:5001

## Ce que tu dois tester

- Publier une annonce et vérifier succès + liste
- Filtrer pour ne voir qu’une catégorie
- Filtre sans résultat → compteur à 0 + message vide

## Critères d’acceptation

- [ ] Les **3 tests fournis** passent
- [ ] Tu ajoutes **au moins 2 tests** (ex. filtre « Toutes », double publication, catégorie affichée sur la ligne)
- [ ] Locators sémantiques : `get_by_label`, `get_by_role`, `get_by_role("link", ...)`
- [ ] Pas de `time.sleep()` — `expect()` si besoin
- [ ] Les tests n’appellent pas Playwright directement (tout passe par le POM)

## Contraintes

- Tu modifies **`pages/`** — pas `tests/` ni `app/`
- Ouvre `app/templates/board.html` avant d’écrire les méthodes
- API Playwright **sync** uniquement