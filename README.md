<<<<<<< HEAD
# Git et GitHub — Le guide complet du débutant

![Git](https://img.shields.io/badge/Git-versionning-F05032?logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-collaboration-181717?logo=github&logoColor=white)
![Niveau](https://img.shields.io/badge/niveau-débutant-2E74B5)
![Licence](https://img.shields.io/badge/licence-MIT-green)

> **Comprendre, installer, versionner, collaborer — sans jargon inutile.**

Ce dépôt contient un guide pratique et complet sur **Git et GitHub**, écrit pour les débutants. Il part du problème concret (« `rapport_final_v2_corrigé.docx`… ») et va jusqu'aux Pull Requests, à la résolution de conflits et aux bonnes pratiques d'un projet data.

## Pourquoi ce guide ?

- **Progressif** : chaque notion est expliquée avant d'être utilisée.
- **Concret** : toutes les commandes sont commentées, avec des exemples réels.
- **Adapté aux data analysts** : notebooks, données, `.gitignore`, `requirements.txt`, projets Python.
- **Orienté bonnes pratiques** : commits lisibles, branches, sécurité, README de portfolio.
- **Multi-format** : Word, PDF, Markdown et page web imprimable.

## Consulter le guide

| Format | Fichier | Usage |
| --- | --- | --- |
| 🌐 **Web** | [`index.html`](index.html) | Version portfolio, navigation latérale, impression |
| 📄 **PDF** | [`Guide_Git_GitHub_Debutant.pdf`](Guide_Git_GitHub_Debutant.pdf) | Lecture hors ligne, partage |
| 📝 **Word** | [`Guide_Git_GitHub_Debutant.docx`](Guide_Git_GitHub_Debutant.docx) | Modification, sommaire mis à jour |
| ⌨️ **Markdown** | [`GUIDE_GIT_GITHUB.md`](GUIDE_GIT_GITHUB.md) | Lecture sur GitHub, contribution |

![Aperçu du guide](assets/apercu.png)

## Ce que vous allez apprendre

| Chapitre | Contenu |
| --- | --- |
| 1. Comprendre | Git vs GitHub, les trois zones, le vocabulaire |
| 2. Installer | Git, identité, SSH, HTTPS, GitHub Desktop |
| 3. Créer un dépôt | Trois scénarios, erreurs classiques |
| 4. Cloner | HTTPS, SSH, clone superficiel |
| 5. Cycle quotidien | `status`, `diff`, `add`, `commit`, `push`, `pull` |
| 6. Branches | Créer, nommer, fusionner, GitHub Flow |
| 7. Pull Requests | Ouvrir, décrire, faire relire, fusionner |
| 8. Collaboration | Rôles, fork, upstream, conflits |
| 9. Bonnes pratiques | Commits atomiques, Conventional Commits, sécurité |
| 10-13 | Fichiers indispensables, projet data, CI, sécurité |
| 14-18 | Dépannage, aide-mémoire, checklist, glossaire, ressources |

## Démarrage rapide

```bash
# 1. Vérifier que Git est installé
git --version

# 2. Configurer son identité (une seule fois)
git config --global user.name "Prénom Nom"
git config --global user.email "prenom.nom@example.com"
git config --global init.defaultBranch main

# 3. Cloner un dépôt
git clone https://github.com/utilisateur/mon-projet.git
cd mon-projet

# 4. Le cycle quotidien
git status
git pull --ff-only
git add fichier.py
git commit -m "feat: ajoute le calcul de la marge"
git push
```

## Structure du dépôt

```text
.
├── README.md                        # cette page
├── GUIDE_GIT_GITHUB.md              # source Markdown du guide
├── index.html                       # version web (portfolio, GitHub Pages)
├── Guide_Git_GitHub_Debutant.pdf    # version PDF
├── Guide_Git_GitHub_Debutant.docx   # version Word
├── assets/
│   └── apercu.png                   # capture d'écran
├── modeles/
│   ├── README_modele.md             # modèle de README de projet
│   ├── pull_request_template.md     # modèle de description de PR
│   └── gitignore_python.txt         # modèle de .gitignore Python/Data
└── outils/
    ├── construire.py                # génère le HTML et le Word depuis le Markdown
    ├── maj_sommaire_word.ps1        # met à jour le sommaire Word
    └── exporter_pdf.ps1             # exporte index.html en PDF (Edge)
```

## Régénérer les documents

Le fichier **`GUIDE_GIT_GITHUB.md` est la source unique**. Le HTML et le Word en sont générés.

```bash
# Prérequis (une seule fois)
pip install markdown python-docx

# Générer index.html et le document Word
python outils/construire.py

# Mettre à jour la table des matières du document Word
powershell -ExecutionPolicy Bypass -File outils/maj_sommaire_word.ps1

# Générer le PDF depuis la version web
powershell -ExecutionPolicy Bypass -File outils/exporter_pdf.ps1
```

## Publier la version web (GitHub Pages)

1. **Settings** → **Pages**.
2. **Source** : *Deploy from a branch*.
3. Branche **main**, dossier **/ (root)**, puis **Save**.
4. La page est publiée à l'adresse `https://UTILISATEUR.github.io/NOM_DU_DEPOT/`.

## Modèles prêts à l'emploi

- [`modeles/README_modele.md`](modeles/README_modele.md) — un README de projet data qui donne envie.
- [`modeles/pull_request_template.md`](modeles/pull_request_template.md) — une description de PR complète.
- [`modeles/gitignore_python.txt`](modeles/gitignore_python.txt) — le `.gitignore` Python/Data expliqué.

## Contribuer

Les corrections et suggestions sont bienvenues. Ouvrez une **issue** ou proposez une **Pull Request** en suivant les bonnes pratiques du guide (branche dédiée, commits clairs, description utile).

## Licence

Ce projet est distribué sous licence **MIT** — voir [`LICENSE`](LICENSE). Vous pouvez le réutiliser, l'adapter et le partager, en conservant la mention de copyright.

## Auteure

**Gaëlle Giroux** — Data Analyst en formation.

Guide rédigé comme support de cours et pièce de portfolio, à partir de la documentation officielle GitHub et Git.
=======
# Git_Hub
>>>>>>> 339ef2a00de81441acea47154b5041e1ce2162a8
