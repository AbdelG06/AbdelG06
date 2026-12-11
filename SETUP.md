# SETUP — installer le profil en 5 minutes

## 1. Créer le dépôt spécial
Sur GitHub : **New repository** → nom **exactement** `AbdelG06` (identique à ton pseudo), **Public**, coche *Add a README*.
GitHub affichera ce README sur ta page de profil.

## 2. Déposer les fichiers
```bash
git clone https://github.com/AbdelG06/AbdelG06.git
cd AbdelG06
# copie ici le contenu de ce dossier : README.md, assets/, scripts/, .github/, SETUP.md
git add . && git commit -m "feat: terminal profile" && git push
```
Les SVG s'animent directement sur GitHub (SMIL, aucun JS). Hard refresh (Ctrl/Cmd+Shift+R) si le cache GitHub garde l'ancienne version.

## 3. Personnaliser
| Quoi | Où |
|---|---|
| Nom du hero, tagline, barres LEARNING/CREATING/DEPLOYING | `scripts/build_assets.py` → `HANDLE`, `TAGLINE`, `BARS` |
| Contenu des commandes du terminal | `build_assets.py` → `SHELL` |
| Les 4 cartes projets (statut, stack, description, repo) | `build_assets.py` → `PROJECTS` |
| Badges de la stack | `README.md` → supprime/ajoute des lignes `<img ...>` (logos : simpleicons.org) |
| Liens de contact | `README.md` → cherche `EDIT` |
| URLs des repos des modules | `README.md` (bloc "SYSTEM_MODULES") **et** `PROJECTS` |

Après modification de `build_assets.py` :
```bash
python3 scripts/build_assets.py      # régénère assets/*.svg (stdlib uniquement)
git add assets && git commit -m "chore: regen assets" && git push
```

## 4. Widgets externes (stats, streak, graphe, visiteurs)
- `github-readme-stats.vercel.app` : instance publique parfois saturée (erreur ou image vide). Solution fiable : déployer ta propre instance gratuite sur Vercel (fork de `anuraghazra/github-readme-stats`, variable `PAT_1`) puis remplacer le domaine dans le README.
- `streak-stats.demolab.com`, `github-readme-activity-graph.vercel.app`, `komarev.com` : aucun réglage requis.
- Pour compter les contributions privées : *Profil → Contribution settings → Private contributions*.

## 5. Snake optionnel
Onglet **Actions** → activer → lancer `snake` une fois → décommenter la ligne `<img ...snake.svg>` dans le README.

## Notes
- Les polices (JetBrains Mono / Fira Code / SF Mono / Consolas) dépendent de la machine du visiteur ; la largeur du texte est forcée (`textLength`), l'alignement reste donc stable partout.
- Les SVG boucle toutes les 14–25 s (typing → pause → reboot).
- Les liens des cartes pointent vers des noms de repos supposés : vérifie qu'ils existent.
