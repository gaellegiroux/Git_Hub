<!--
title: Git et GitHub
subtitle: Le guide complet du débutant
tagline: Comprendre, installer, versionner, collaborer — sans jargon inutile
author: Gaëlle Giroux
role: Data Analyst en formation
date: 2 décembre 2026
version: 1.0
-->

# Git et GitHub — Le guide complet du débutant

![Git](https://img.shields.io/badge/Git-versionning-F05032?logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-collaboration-181717?logo=github&logoColor=white)
![Niveau](https://img.shields.io/badge/niveau-débutant-2E74B5)
![Licence](https://img.shields.io/badge/licence-MIT-green)

> **En une phrase.** Git enregistre l'histoire de votre projet sur votre ordinateur ; GitHub publie cette histoire et permet de travailler à plusieurs. Ce guide vous fait passer de « je ne sais pas ce qu'est un commit » à « je collabore proprement sur un dépôt ».
>
> **Public** : débutant complet, étudiant, data analyst, autodidacte.
> **Durée de lecture** : environ 1 h 30 en lecture continue ; c'est surtout un guide de référence. **À garder sous la main** : les chapitres 5, 9 et 15 sont ceux que l'on relit le plus.

## Sommaire

<!-- TOC -->
- [0. Comment utiliser ce guide](#0-comment-utiliser-ce-guide)
- [1. Comprendre Git et GitHub](#1-comprendre-git-et-github)
  - [1.1 Le problème que Git résout](#11-le-problème-que-git-résout)
  - [1.2 Git et GitHub, deux choses différentes](#12-git-et-github-deux-choses-différentes)
  - [1.3 Les trois zones de Git](#13-les-trois-zones-de-git)
  - [1.4 Le vocabulaire indispensable](#14-le-vocabulaire-indispensable)
  - [1.5 Le trajet d'une modification](#15-le-trajet-dune-modification)
- [2. Installer et configurer Git](#2-installer-et-configurer-git)
  - [2.1 Installer Git](#21-installer-git)
  - [2.2 Vérifier l'installation](#22-vérifier-linstallation)
  - [2.3 Configurer son identité (une seule fois par machine)](#23-configurer-son-identité-une-seule-fois-par-machine)
  - [2.4 Régler les fins de ligne (important en équipe)](#24-régler-les-fins-de-ligne-important-en-équipe)
  - [2.5 Choisir son éditeur de texte](#25-choisir-son-éditeur-de-texte)
  - [2.6 S'authentifier auprès de GitHub](#26-sauthentifier-auprès-de-github)
  - [2.7 Vérifier sa configuration](#27-vérifier-sa-configuration)
  - [2.8 Configurer GitHub Desktop (alternative sans ligne de commande)](#28-configurer-github-desktop-alternative-sans-ligne-de-commande)
- [3. Créer son premier dépôt](#3-créer-son-premier-dépôt)
  - [3.1 Les trois façons de partir](#31-les-trois-façons-de-partir)
  - [3.2 Scénario A — Créer le dépôt sur GitHub (recommandé)](#32-scénario-a--créer-le-dépôt-sur-github-recommandé)
  - [3.3 Scénario B — Démarrer depuis un dossier local existant](#33-scénario-b--démarrer-depuis-un-dossier-local-existant)
  - [3.4 Scénario C — Avec GitHub Desktop](#34-scénario-c--avec-github-desktop)
  - [3.5 L'erreur classique : deux historiques sans ancêtre commun](#35-lerreur-classique--deux-historiques-sans-ancêtre-commun)
- [4. Cloner un dépôt existant](#4-cloner-un-dépôt-existant)
- [5. Le cycle de travail quotidien](#5-le-cycle-de-travail-quotidien)
  - [5.1 La routine en six commandes](#51-la-routine-en-six-commandes)
  - [5.2 git status — votre tableau de bord](#52-git-status--votre-tableau-de-bord)
  - [5.3 git diff — voir avant d'enregistrer](#53-git-diff--voir-avant-denregistrer)
  - [5.4 git add — choisir ce qui entre dans le commit](#54-git-add--choisir-ce-qui-entre-dans-le-commit)
  - [5.5 git commit — enregistrer une version](#55-git-commit--enregistrer-une-version)
  - [5.6 git push — publier sur GitHub](#56-git-push--publier-sur-github)
  - [5.7 git pull — récupérer le travail des autres](#57-git-pull--récupérer-le-travail-des-autres)
  - [5.8 Exemple complet — une journée de data analyst](#58-exemple-complet--une-journée-de-data-analyst)
  - [5.9 Les commandes de tous les jours](#59-les-commandes-de-tous-les-jours)
- [6. Les branches](#6-les-branches)
  - [6.1 Pourquoi utiliser des branches](#61-pourquoi-utiliser-des-branches)
  - [6.2 Les commandes essentielles](#62-les-commandes-essentielles)
  - [6.3 Nommer ses branches](#63-nommer-ses-branches)
  - [6.4 Fusionner une branche en local](#64-fusionner-une-branche-en-local)
  - [6.5 Le workflow GitHub Flow](#65-le-workflow-github-flow)
- [7. Les Pull Requests](#7-les-pull-requests)
  - [7.1 Définition d'une Pull Request](#71-définition-dune-pull-request)
  - [7.2 Créer une Pull Request, pas à pas](#72-créer-une-pull-request-pas-à-pas)
  - [7.3 Une bonne description de Pull Request](#73-une-bonne-description-de-pull-request)
  - [7.4 Revue et corrections](#74-revue-et-corrections)
  - [7.5 Fusionner et nettoyer](#75-fusionner-et-nettoyer)
  - [7.6 Cas particuliers utiles](#76-cas-particuliers-utiles)
- [8. Collaborer sur un projet](#8-collaborer-sur-un-projet)
  - [8.1 Les niveaux d'accès GitHub](#81-les-niveaux-daccès-github)
  - [8.2 Inviter un collaborateur](#82-inviter-un-collaborateur)
  - [8.3 Travailler à plusieurs sur le même dépôt](#83-travailler-à-plusieurs-sur-le-même-dépôt)
  - [8.4 Fork et upstream](#84-fork-et-upstream)
  - [8.5 Résoudre un conflit, pas à pas](#85-résoudre-un-conflit-pas-à-pas)
  - [8.6 Bonnes pratiques de collaboration](#86-bonnes-pratiques-de-collaboration)
- [9. Les bonnes pratiques Git](#9-les-bonnes-pratiques-git)
  - [9.1 Un commit = une idée](#91-un-commit--une-idée)
  - [9.2 Écrire un bon message de commit](#92-écrire-un-bon-message-de-commit)
  - [9.3 Les dix règles d'or](#93-les-dix-règles-dor)
  - [9.4 Ce qu'il ne faut jamais versionner](#94-ce-quil-ne-faut-jamais-versionner)
  - [9.5 À quelle fréquence committer et pousser](#95-à-quelle-fréquence-committer-et-pousser)
  - [9.6 Bien utiliser .gitignore](#96-bien-utiliser-gitignore)
  - [9.7 Protéger ses secrets](#97-protéger-ses-secrets)
  - [9.8 Un README qui donne envie](#98-un-readme-qui-donne-envie)
  - [9.9 Structurer son dépôt](#99-structurer-son-dépôt)
- [10. Les fichiers indispensables d'un dépôt](#10-les-fichiers-indispensables-dun-dépôt)
- [11. Organiser un projet de data analyst sur GitHub](#11-organiser-un-projet-de-data-analyst-sur-github)
  - [11.1 Une arborescence type](#111-une-arborescence-type)
  - [11.2 Gérer les notebooks Jupyter](#112-gérer-les-notebooks-jupyter)
  - [11.3 Gérer les données](#113-gérer-les-données)
  - [11.4 Dépendances et environnement Python](#114-dépendances-et-environnement-python)
  - [11.5 Exemple de README pour un projet data](#115-exemple-de-readme-pour-un-projet-data)
- [12. Automatiser avec GitHub Actions](#12-automatiser-avec-github-actions)
  - [12.1 À quoi ça sert](#121-à-quoi-ça-sert)
  - [12.2 Un premier workflow](#122-un-premier-workflow)
  - [12.3 Bonnes pratiques CI](#123-bonnes-pratiques-ci)
- [13. Sécurité](#13-sécurité)
- [14. Dépannage — les erreurs du débutant](#14-dépannage--les-erreurs-du-débutant)
  - [14.1 Tableau de diagnostic rapide](#141-tableau-de-diagnostic-rapide)
  - [14.2 Les cas détaillés](#142-les-cas-détaillés)
- [15. Aide-mémoire des commandes](#15-aide-mémoire-des-commandes)
  - [15.1 Configuration](#151-configuration)
  - [15.2 Cycle quotidien](#152-cycle-quotidien)
  - [15.3 Branches et fusion](#153-branches-et-fusion)
  - [15.4 Remotes](#154-remotes)
  - [15.5 Annuler, réparer](#155-annuler-réparer)
- [16. Checklist du débutant](#16-checklist-du-débutant)
  - [Avant le premier commit](#avant-le-premier-commit)
  - [Avant chaque commit](#avant-chaque-commit)
  - [Avant chaque push](#avant-chaque-push)
  - [Avant chaque Pull Request](#avant-chaque-pull-request)
  - [Avant de rendre un dépôt public](#avant-de-rendre-un-dépôt-public)
- [17. Glossaire](#17-glossaire)
- [18. Ressources officielles](#18-ressources-officielles)
- [Annexe A — Modèle de README](#annexe-a--modèle-de-readme)
- [Annexe B — Modèle de Pull Request](#annexe-b--modèle-de-pull-request)
- [Annexe C — Modèle de .gitignore Python et Data](#annexe-c--modèle-de-gitignore-python-et-data)
- [Annexe D — Modèle de messages de commit](#annexe-d--modèle-de-messages-de-commit)
- [Et maintenant](#et-maintenant)
<!-- /TOC -->

## 0. Comment utiliser ce guide

Ce document est une **procédure** : on peut le lire de bout en bout, mais aussi l'ouvrir directement au chapitre dont on a besoin. Il est volontairement plus complet qu'un aide-mémoire, tout en restant accessible sans expérience préalable.

**Conventions de lecture**

- Les blocs sur fond gris sont des **commandes à taper dans un terminal**. Le symbole `#` introduit un commentaire : tout ce qui suit le `#` sur la ligne est une explication, Git l'ignore.
- `git status` en ligne signale une commande ou un nom de fichier.
- 💡 signale une astuce ou un raccourci. ⚠️ signale un piège classique. ✅ signale une bonne pratique à retenir.
- Les valeurs entre chevrons, comme `<URL_DU_DEPOT>`, sont à remplacer. **Ne tapez pas les chevrons.**
- Les exemples utilisent un projet imaginaire, `mon-projet`, et un dépôt `https://github.com/utilisateur/mon-projet.git`. Adaptez-les à votre cas.

**Quel terminal utiliser ?**

| Système | Terminal conseillé | Remarque |
| --- | --- | --- |
| Windows | **Git Bash** (installé avec Git) | Les commandes de ce guide y fonctionnent telles quelles. |
| Windows | PowerShell | Fonctionne aussi ; quelques commandes système diffèrent. |
| macOS | Terminal ou iTerm | Rien à installer de plus si Git est présent. |
| Linux | Terminal de votre distribution | Git est souvent déjà installé. |

Ouvrez le terminal **à la racine du projet** (le dossier qui contient vos fichiers). Pour vérifier où vous êtes, tapez `pwd` (macOS/Linux/Git Bash) ou `cd` (Windows). Pour vous déplacer : `cd chemin/vers/le/dossier`.

⚠️ **Le terminal ne devine rien.** Si Git répond `not a git repository`, c'est presque toujours que vous n'êtes pas dans le bon dossier, ou que le dossier n'a pas encore été initialisé.

✅ **Avant de contribuer à un dépôt existant**, lisez toujours `README.md` puis `CONTRIBUTING.md` s'il existe : chaque projet a ses conventions (nom des branches, format des commits, commandes de test).

## 1. Comprendre Git et GitHub

### 1.1 Le problème que Git résout

Sans outil de version, on produit vite ceci :

```text
rapport_final.docx
rapport_final_v2.docx
rapport_final_v2_corrigé.docx
rapport_final_v2_corrigé_mail_du_12.docx
rapport_final_VRAIMENT_final.docx
```

Quel est le bon fichier ? Qui a modifié quoi ? Comment revenir à la version d'hier ? Comment fusionner le travail de deux personnes ? Personne ne le sait, et une copie perdue est une copie perdue.

Git répond à ces questions avec trois idées simples :

1. **Un historique complet.** Chaque enregistrement (un *commit*) est une photo du projet à un instant donné, avec un auteur, une date, un message et un identifiant unique.
2. **Des lignes de travail parallèles.** Les *branches* permettent de tester une idée sans casser la version qui fonctionne.
3. **Une fusion maîtrisée.** Git sait comparer deux versions et aider à les réunir, même quand plusieurs personnes ont modifié les mêmes fichiers.

> **Analogie.** Imaginez un jeu vidéo : Git crée une **sauvegarde** à chaque étape importante, vous permet de **recharger** une sauvegarde ancienne et de créer des **chemins alternatifs** pour essayer un niveau sans perdre votre progression.

### 1.2 Git et GitHub, deux choses différentes

C'est la confusion numéro un des débutants. Git et GitHub ne sont pas la même chose.

| | **Git** | **GitHub** |
| --- | --- | --- |
| Nature | Logiciel de gestion de versions | Plateforme web d'hébergement et de collaboration |
| Où | Sur votre ordinateur | Sur Internet (serveurs de GitHub) |
| Internet requis | Non | Oui |
| Rôle | Enregistrer l'historique des modifications | Publier les dépôts, gérer les Pull Requests, les issues, les droits |
| Créé par | Linus Torvalds, en 2005 | Entreprise GitHub (Microsoft), en 2008 |
| Prix | Gratuit et open source | Gratuit pour les projets publics ; offres payantes pour les entreprises |

> **Analogie.** Git est l'**appareil photo** (il capture les versions) ; GitHub est l'**album partagé en ligne** (il stocke et montre les photos, et permet aux autres d'annoter). On peut très bien utiliser Git sans GitHub, mais GitHub sans Git n'existe pas.

**Il existe d'autres plateformes que GitHub** : GitLab, Bitbucket, Codeberg, Gitea. Elles reposent toutes sur Git. Les compétences acquises ici sont donc transférables : seuls les boutons changent.

> **Git est décentralisé.** Chaque clone contient l'historique complet. Vous pouvez travailler dans le train, sans réseau, puis synchroniser plus tard. GitHub n'est qu'un des dépôts distants possibles, pas le centre unique du projet.

### 1.3 Les trois zones de Git

Toute la logique de Git tient dans ce schéma. Prenez le temps de le comprendre : il explique 80 % des commandes.

```text
  VOS FICHIERS                ZONE DE PRÉPARATION           HISTORIQUE LOCAL
  (working directory)         (index / staging)            (dépôt local, .git)

  je modifie un fichier  →    git add       →  fichier  →   git commit    →  commit
                              « je choisis      prêt          « j'enregistre
                                ce que je                       la photo »
                                veux garder »

                                                                    │
                                                                    │ git push
                                                                    ▼
                                                          GITHUB (dépôt distant)
                                                                    │
                                                                    │ git pull
                                                                    ▼
                                                          votre ordinateur
```

| Zone | Nom technique | Ce qu'elle contient | Commande associée |
| --- | --- | --- | --- |
| Vos fichiers | *working tree* | L'état actuel du dossier, avec vos modifications non enregistrées | `git status`, `git diff` |
| Zone de préparation | *index* ou *staging area* | Ce qui entrera dans le prochain commit | `git add`, `git restore --staged` |
| Historique local | *repository* | Tous les commits, stockés dans le dossier caché `.git/` | `git commit`, `git log` |
| Dépôt distant | *remote* | La copie hébergée sur GitHub | `git push`, `git pull`, `git fetch` |

💡 **Pourquoi une zone intermédiaire ?** Pour choisir précisément ce que l'on enregistre. Si vous avez corrigé un bug *et* renommé une variable sans rapport, `git add` vous permet de ne committer que le bug : l'historique reste lisible.

### 1.4 Le vocabulaire indispensable

| Terme | Définition simple |
| --- | --- |
| **Dépôt** (*repository*, *repo*) | Un projet et tout son historique. Il existe en local et, souvent, sur GitHub. |
| **Commit** | Un enregistrement de l'état du projet, avec un message et un identifiant unique (SHA). |
| **Branche** (*branch*) | Une ligne de travail indépendante. `main` est la branche principale. |
| **`main`** | Nom par défaut de la branche principale depuis 2020 (avant : `master`). |
| **Remote** | Un dépôt distant nommé. Le plus souvent `origin`, c'est-à-dire GitHub. |
| **`origin`** | Nom conventionnel du dépôt distant d'origine. Ce n'est pas un mot-clé magique. |
| **Clone** | Copie locale complète d'un dépôt distant, historique compris. |
| **`git add`** | Placer des modifications dans la zone de préparation. |
| **`git commit`** | Enregistrer le contenu de la zone de préparation dans l'historique local. |
| **`git push`** | Envoyer les commits locaux vers GitHub. |
| **`git pull`** | Récupérer les commits de GitHub et les intégrer à la branche courante. |
| **`git fetch`** | Récupérer les informations de GitHub **sans** modifier vos fichiers. |
| **Pull Request** (PR) | Proposition de fusion d'une branche vers une autre, avec discussion et validation. |
| **Merge** | Fusion de deux branches. |
| **Conflit** | Situation où Git ne peut pas fusionner seul deux modifications du même passage ; vous tranchez. |
| **Fork** | Copie d'un dépôt d'autrui dans votre propre compte GitHub. |
| **Issue** | Ticket de discussion : bug, idée, question, tâche à faire. |
| **Tag** | Étiquette posée sur un commit (souvent une version, par exemple `v1.0.0`). |
| **`README.md`** | Fichier de présentation affiché automatiquement sur la page du dépôt. |
| **`.gitignore`** | Liste des fichiers que Git doit ignorer. |
| **HEAD** | Pointeur vers le commit sur lequel vous êtes actuellement. |

### 1.5 Le trajet d'une modification

Voici ce qui se passe concrètement quand vous travaillez :

1. Vous **modifiez** un fichier dans votre éditeur (VS Code, PyCharm, Excel… non, pas Excel : Git gère mal les fichiers binaires, nous y reviendrons).
2. `git status` vous montre que le fichier est **modifié** (en rouge).
3. `git add fichier.py` le place dans la **zone de préparation** (en vert).
4. `git commit -m "message"` crée un **commit** dans votre historique local.
5. `git push` envoie ce commit sur **GitHub**.
6. Un collègue fait `git pull` et récupère votre travail.

> **À retenir.** `git add` ne sauvegarde rien définitivement : il prépare. C'est `git commit` qui crée la version. Et c'est `git push` qui la partage.

## 2. Installer et configurer Git

### 2.1 Installer Git

**Windows**

1. Téléchargez l'installateur sur [git-scm.com/download/win](https://git-scm.com/download/win).
2. Lancez-le en laissant les options par défaut. Elles conviennent à la grande majorité des usages.
3. Git Bash est installé en même temps : c'est le terminal que nous conseillons.

En ligne de commande, avec le gestionnaire de paquets Windows :

```bash
# Installer Git avec winget (Windows 10/11)
winget install --id Git.Git -e --source winget
```

**macOS**

```bash
# Option 1 : installer les outils de développement Apple, qui contiennent Git
xcode-select --install

# Option 2 : avec Homebrew
brew install git
```

**Linux (Debian / Ubuntu)**

```bash
sudo apt update
sudo apt install git
```

### 2.2 Vérifier l'installation

```bash
# Affiche la version installée. Si une version s'affiche, Git est prêt.
git --version
# Exemple de résultat : git version 2.47.1.windows.1
```

Si le terminal répond `command not found` ou `n'est pas reconnu`, fermez puis rouvrez le terminal. Si le problème persiste, Git n'est pas dans le `PATH` : réinstallez en cochant l'option d'ajout au `PATH`.

### 2.3 Configurer son identité (une seule fois par machine)

Git signe chaque commit avec un nom et une adresse e-mail. Ces informations sont **publiques** dans l'historique : utilisez l'adresse associée à votre compte GitHub, ou l'adresse privée que GitHub fournit (`PRENOM@users.noreply.github.com`).

```bash
# Votre nom, tel qu'il apparaîtra dans l'historique
git config --global user.name "Prénom Nom"

# Votre adresse e-mail GitHub (celle du compte, ou l'adresse noreply)
git config --global user.email "prenom.nom@example.com"

# Nom de la branche par défaut des nouveaux dépôts : main
git config --global init.defaultBranch main
```

⚠️ **Ne mettez jamais de mot de passe, de jeton ou de clé dans ces commandes.** Git ne stocke pas vos identifiants ici.

### 2.4 Régler les fins de ligne (important en équipe)

Windows et macOS/Linux n'écrivent pas les fins de ligne de la même façon. Sans réglage, Git peut afficher des fichiers entièrement modifiés alors que vous n'avez touché à rien.

```bash
# Windows : convertir en CRLF à l'extraction, en LF à l'enregistrement
git config --global core.autocrlf true

# macOS / Linux : convertir uniquement à l'extraction
git config --global core.autocrlf input
```

✅ **La règle d'équipe** doit être fixée dans un fichier `.gitattributes` à la racine du projet :

```text
# .gitattributes — à versionner avec le projet
* text=auto
*.sh text eol=lf
*.bat text eol=crlf
```

### 2.5 Choisir son éditeur de texte

Certaines commandes ouvrent un éditeur (par exemple pour un message de commit sans `-m`). Pour éviter l'éditeur par défaut peu confortable :

```bash
# Utiliser VS Code comme éditeur de commit
git config --global core.editor "code --wait"

# Ou Notepad++ sous Windows
git config --global core.editor "'C:/Program Files/Notepad++/notepad++.exe' -multiInst -notepad"
```

### 2.6 S'authentifier auprès de GitHub

GitHub refuse les mots de passe classiques depuis 2021. Deux méthodes sont possibles : **HTTPS** (simple) ou **SSH** (plus confortable à long terme).

#### Option A — HTTPS avec Git Credential Manager (recommandé pour débuter)

Sur Windows, Git Credential Manager est installé avec Git. Au premier `git clone` ou `git push`, une fenêtre s'ouvre : connectez-vous à GitHub dans le navigateur et autorisez l'accès. Git mémorise ensuite vos identifiants.

Si Git vous demande un mot de passe dans le terminal, **ce n'est pas votre mot de passe GitHub** : il faut un **jeton personnel** (*Personal Access Token*, PAT).

1. GitHub → votre avatar → **Settings**.
2. Dans le menu de gauche, tout en bas : **Developer settings**.
3. **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
4. Donnez un nom, une date d'expiration courte (30 à 90 jours).
5. **Repository access** : *Only select repositories*, puis choisissez le dépôt concerné.
6. **Permissions** → *Repository permissions* → **Contents : Read and write**.
7. Générez, puis copiez le jeton immédiatement : il ne sera plus affiché.

Utilisez ce jeton **comme mot de passe** quand Git le demande. Ne le collez jamais dans un fichier du projet.

#### Option B — SSH (recommandé pour la suite)

Une clé SSH évite de saisir un jeton à chaque opération.

```bash
# 1. Vérifier si une clé existe déjà
ls -al ~/.ssh

# 2. Créer une clé ed25519 (plus moderne et plus sûre que RSA)
#    Remplacez l'e-mail par celui de votre compte GitHub
ssh-keygen -t ed25519 -C "prenom.nom@example.com"

# 3. Appuyer sur Entrée pour accepter l'emplacement par défaut,
#    puis choisir une phrase secrète (recommandé) ou laisser vide.

# 4. Démarrer l'agent SSH
eval "$(ssh-agent -s)"

# 5. Ajouter la clé à l'agent
ssh-add ~/.ssh/id_ed25519

# 6. Afficher la clé PUBLIQUE (celle qu'on copie sur GitHub)
cat ~/.ssh/id_ed25519.pub
```

Sous Windows PowerShell, `cat` fonctionne, mais pour copier directement dans le presse-papiers :

```powershell
# Copier la clé publique dans le presse-papiers (Windows)
Get-Content ~/.ssh/id_ed25519.pub | Set-Clipboard
```

Sous macOS : `pbcopy < ~/.ssh/id_ed25519.pub`.

Ensuite, sur GitHub : **Settings** → **SSH and GPG keys** → **New SSH key**. Donnez un titre (par exemple « PC perso »), collez la clé **publique**, validez.

```bash
# Tester la connexion. La première fois, tapez « yes » pour accepter l'empreinte.
ssh -T git@github.com
# Réponse attendue : Hi utilisateur! You've successfully authenticated...
```

⚠️ **Ne partagez jamais** le fichier `id_ed25519` (sans `.pub`) : c'est la clé privée. Seule la clé `.pub` se dépose sur GitHub.

### 2.7 Vérifier sa configuration

```bash
# Afficher toute la configuration, avec le fichier d'origine
git config --global --list --show-origin
```

Vous devez y retrouver au minimum `user.name`, `user.email` et `init.defaultbranch=main`.

### 2.8 Configurer GitHub Desktop (alternative sans ligne de commande)

Si le terminal vous intimide au début :

1. Téléchargez [GitHub Desktop](https://desktop.github.com/) et installez-le.
2. Connectez-vous avec votre compte GitHub.
3. **File → Clone repository** pour récupérer un dépôt existant, ou **File → New repository** pour en créer un.
4. Les boutons **Fetch origin** et **Push origin** remplacent `git pull` et `git push`.

✅ GitHub Desktop reste un outil sérieux : il utilise Git en coulisses. Apprendre les commandes permet simplement de comprendre ce qui se passe et de travailler partout.

## 3. Créer son premier dépôt

### 3.1 Les trois façons de partir

| Situation | Méthode conseillée | Pourquoi |
| --- | --- | --- |
| Projet neuf, aucun fichier local | **Créer sur GitHub puis cloner** | Le plus simple : GitHub crée le README et le `.gitignore`. |
| Dossier local déjà rempli | **Initialiser en local puis connecter** | On ne perd pas les fichiers existants. |
| Vous préférez les boutons | **GitHub Desktop** | Même résultat, sans commandes. |

⚠️ **Ne mélangez pas les deux premières méthodes sur un même projet** : vous créeriez deux historiques sans ancêtre commun. C'est l'erreur la plus fréquente des débutants, et elle se répare, mais autant l'éviter.

### 3.2 Scénario A — Créer le dépôt sur GitHub (recommandé)

**Sur le site**

1. Connectez-vous à [github.com](https://github.com).
2. Cliquez sur le **+** en haut à droite → **New repository**.
3. **Repository name** : `mon-projet` (minuscules, tirets, pas d'espaces).
4. **Description** : une phrase claire, elle s'affiche sur la page du dépôt.
5. **Visibility** : *Public* si vous voulez le montrer (portfolio), *Private* sinon.
6. Cochez **Add a README file**.
7. Choisissez **Add .gitignore** → *Python* si votre projet est en Python.
8. Choisissez une **licence** (MIT est un bon défaut pour un projet personnel).
9. Cliquez sur **Create repository**.

**Sur votre ordinateur**

```bash
# 1. Se placer dans le dossier qui contiendra le projet
cd ~/Documents/Projets

# 2. Cloner le dépôt (l'URL se copie via le bouton vert « Code »)
git clone https://github.com/utilisateur/mon-projet.git

# 3. Entrer dans le dossier créé
cd mon-projet

# 4. Vérifier que tout est en ordre
git status
# Réponse attendue : On branch main / nothing to commit, working tree clean
```

Vous pouvez maintenant ajouter vos fichiers, puis suivre le cycle du chapitre 5.

### 3.3 Scénario B — Démarrer depuis un dossier local existant

Vous avez déjà un dossier `analyse-ventes/` avec des fichiers, et vous voulez le publier.

**Étape 1 — Créer un dépôt vide sur GitHub.** Même procédure que ci-dessus, mais **ne cochez rien** : ni README, ni `.gitignore`, ni licence. Un dépôt totalement vide n'affiche pas d'historique.

**Étape 2 — Initialiser et publier en local.**

```bash
# 1. Entrer dans le dossier du projet
cd ~/Documents/Projets/analyse-ventes

# 2. Initialiser le dépôt avec la branche main
git init -b main

# 3. Vérifier l'état : les fichiers apparaissent en rouge (non suivis)
git status

# 4. Créer un .gitignore AVANT d'ajouter quoi que ce soit
#    (voir section 9.6 et l'annexe C pour un modèle)
#    Puis ajouter les fichiers à protéger
git add README.md .gitignore analyse.py

# 5. Relire ce qui va être enregistré : rien de secret, rien d'énorme
git diff --cached

# 6. Premier commit
git commit -m "chore: initialise le projet"

# 7. Connecter le dépôt GitHub (l'URL du dépôt vide)
git remote add origin https://github.com/utilisateur/analyse-ventes.git

# 8. Vérifier que origin pointe au bon endroit
git remote -v

# 9. Publier et lier la branche locale à la branche distante
git push -u origin main
```

💡 `git push -u origin main` ne se fait qu'**une fois**. Le `-u` (pour *upstream*) mémorise la destination : ensuite, `git push` suffit.

### 3.4 Scénario C — Avec GitHub Desktop

1. **File → New repository**.
2. Choisissez un nom, un dossier local, cochez éventuellement « Initialize with a README » et un `.gitignore` Python.
3. Cliquez sur **Create repository**.
4. En haut, cliquez sur **Publish repository**. Décochez « Keep this code private » si vous voulez un dépôt public.
5. Le dépôt apparaît sur votre compte GitHub.

### 3.5 L'erreur classique : deux historiques sans ancêtre commun

Symptôme, au moment du `git push` :

```text
! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/...'
hint: Updates were rejected because the remote contains work that you do not have locally.
```

**Cause** : vous avez coché « Add a README » sur GitHub **et** créé un commit en local. Les deux historiques sont indépendants.

**Solution simple : fusionner les deux historiques**

```bash
# Récupérer l'historique GitHub et le fusionner avec le vôtre
git pull origin main --allow-unrelated-histories --no-edit

# Résoudre les éventuels conflits (le README, souvent), puis :
git push -u origin main
```

**Alternative : rebaser pour un historique linéaire**

```bash
# 1. Récupérer l'historique GitHub sans l'intégrer
git fetch origin

# 2. Rejouer votre commit local au-dessus de celui de GitHub
git rebase origin/main

# 3. Pousser
git push -u origin main
```

⚠️ **Ne tapez pas `git push --force` pour « régler » ce problème** : vous écraseriez l'historique distant, et potentiellement le travail d'autres personnes.

## 4. Cloner un dépôt existant

Cloner, c'est télécharger un dépôt **avec tout son historique**, et le relier automatiquement à GitHub.

```bash
# 1. Se placer dans le dossier parent
cd ~/Documents/Projets

# 2. Cloner (URL HTTPS ou SSH, via le bouton vert « Code » sur GitHub)
git clone https://github.com/organisation/depot.git

# 3. Entrer dans le dossier
cd depot

# 4. Vérifier l'état et la connexion
git status
git remote -v
git branch --show-current
```

Résultat attendu de `git remote -v` :

```text
origin  https://github.com/organisation/depot.git (fetch)
origin  https://github.com/organisation/depot.git (push)
```

**Quelques variantes utiles**

```bash
# Cloner dans un dossier portant un autre nom
git clone https://github.com/organisation/depot.git mon-dossier

# Cloner une seule branche (utile pour un très gros dépôt)
git clone --branch dev --single-branch https://github.com/organisation/depot.git

# Cloner sans tout l'historique (clone superficiel, pour consulter rapidement)
git clone --depth 1 https://github.com/organisation/depot.git

# Récupérer aussi les sous-modules, si le projet en utilise
git clone --recurse-submodules https://github.com/organisation/depot.git
```

**Après un clone, prenez l'habitude de :**

1. Lire `README.md`, puis `CONTRIBUTING.md` s'il existe.
2. Identifier les versions de Python, Node, etc. demandées.
3. Créer un environnement isolé et installer les dépendances (voir chapitre 11).
4. Vérifier si le projet utilise Git LFS (`git lfs install`) ou des sous-modules.
5. **Ne pas exécuter un script inconnu** sans l'avoir lu, surtout s'il vient d'une source non fiable.

💡 Un `git clone` ne télécharge **pas** les fichiers ignorés (secrets, données locales, environnements virtuels). C'est normal : il faudra peut-être recréer un `.env` à partir du `.env.example` et réinstaller les dépendances.

## 5. Le cycle de travail quotidien

C'est le cœur du guide. 90 % de votre usage de Git tient dans ce chapitre.

### 5.1 La routine en six commandes

```bash
# 1. Où en suis-je ?
git status

# 2. Me mettre à jour (avant de commencer à travailler)
git pull

# 3. Travailler... puis regarder ce que j'ai changé
git diff

# 4. Choisir ce que j'enregistre
git add fichier.py

# 5. Enregistrer une version avec un message clair
git commit -m "feat: ajoute le calcul de la marge"

# 6. Publier sur GitHub
git push
```

> **Retenez l'ordre.** `status` → `pull` → travail → `diff` → `add` → `commit` → `push`. Avec le temps, cela devient un réflexe.

### 5.2 `git status` — votre tableau de bord

```bash
git status
```

Exemple de sortie :

```text
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:          # en vert : prêt pour le commit
  (use "git restore --staged <file>..." to unstage)
        modified:   src/analyse.py

Changes not staged for commit:    # en rouge : modifié mais pas préparé
  (use "git add <file>..." to update what will be committed)
        modified:   README.md

Untracked files:                  # en rouge : jamais suivi par Git
  (use "git add <file>..." to include in what will be committed)
        rapport.csv
```

| Mention | Signification | Que faire |
| --- | --- | --- |
| *Untracked* | Fichier jamais ajouté à Git | `git add` s'il doit être versionné, sinon `.gitignore` |
| *Modified* (non staged) | Fichier suivi, modifié, pas préparé | `git add` après relecture |
| *Changes to be committed* | Fichier dans la zone de préparation | Prêt pour `git commit` |
| *nothing to commit, working tree clean* | Aucune modification en attente | Tout est enregistré |

La version courte, très pratique :

```bash
# Statut compact : une ligne par fichier
git status --short
# M  = modifié et préparé    MM = modifié + re-modifié après add
# A  = nouveau et préparé    ?? = non suivi
```

💡 **Lancez `git status` tout le temps.** C'est gratuit, sans risque, et cela évite 90 % des erreurs.

### 5.3 `git diff` — voir avant d'enregistrer

```bash
# Différences entre vos fichiers et la dernière version enregistrée
git diff

# Différences entre la zone de préparation et le dernier commit
# (ce qui va réellement partir dans le commit)
git diff --cached

# Tout ce qui a changé depuis le dernier commit (préparé + non préparé)
git diff HEAD

# Seulement les noms de fichiers concernés
git diff --name-only
```

Dans la sortie, les lignes précédées de `+` sont ajoutées, celles précédées de `-` sont supprimées. Les lignes `@@ ... @@` indiquent l'emplacement du bloc modifié.

✅ **Relisez `git diff --cached` avant chaque commit.** C'est le dernier filet de sécurité contre un secret ou un fichier indésirable.

### 5.4 `git add` — choisir ce qui entre dans le commit

```bash
# Ajouter un fichier précis (la méthode recommandée)
git add src/analyse.py

# Ajouter un dossier entier
git add tests/

# Ajouter tous les fichiers modifiés et nouveaux du dossier courant
# ⚠️ À faire seulement après avoir vérifié git status
git add .

# Ajouter tout, y compris les suppressions
git add -A

# Choisir interactivement des morceaux de fichiers (hunk par hunk)
git add -p
```

⚠️ **`git add .` est pratique, mais dangereux sans `.gitignore`.** Il peut embarquer un `.env`, un dossier `.venv/`, un fichier de données de 2 Go ou une capture d'écran inutile. Vérifiez toujours avec `git status` **avant**.

Pour retirer un fichier de la zone de préparation sans perdre vos modifications :

```bash
git restore --staged fichier.py
```

### 5.5 `git commit` — enregistrer une version

```bash
# Commit avec un message sur une ligne
git commit -m "feat: ajoute l'export CSV des ventes"

# Commit avec un message détaillé (plusieurs -m créent des paragraphes)
git commit -m "fix: corrige le calcul de TVA" -m "Le taux était appliqué deux fois sur les lignes négatives. Ajout d'un test de non-régression."
```

Un bon message de commit répond à **pourquoi**, pas seulement à **quoi** : le code montre déjà le « quoi ».

```text
✅ feat: ajoute le filtre par région dans le tableau de bord
✅ fix: évite une division par zéro quand le panier est vide
✅ docs: documente l'installation sous Windows

❌ update
❌ modifs
❌ ça marche enfin
❌ asdf
```

Nous détaillons la convention dans le chapitre 9.

**Corriger le dernier commit** (uniquement s'il n'est pas encore publié) :

```bash
# Ajouter un fichier oublié au dernier commit, sans changer le message
git add fichier_oublie.py
git commit --amend --no-edit

# Modifier le message du dernier commit
git commit --amend -m "feat: message corrigé"
```

⚠️ `--amend` **remplace** le commit : son identifiant change. Ne l'utilisez jamais sur un commit déjà poussé et partagé.

### 5.6 `git push` — publier sur GitHub

```bash
# Premier envoi d'une branche : lier la branche locale à la branche distante
git push -u origin ma-branche

# Ensuite, simplement
git push
```

**Si le push est refusé** :

```text
! [rejected]  main -> main (fetch first)
```

Cela signifie que GitHub contient des commits que vous n'avez pas. La bonne réaction :

```bash
# 1. Récupérer et intégrer les changements distants
git pull --ff-only

# 2. Si des conflits apparaissent, les résoudre (chapitre 8.5)

# 3. Pousser à nouveau
git push
```

⚠️ **`git push --force` n'est pas une solution.** Il écrase l'historique distant et peut détruire le travail de vos collègues. Si vous devez vraiment réécrire une branche personnelle, utilisez `--force-with-lease`, qui refuse l'opération si quelqu'un a poussé entre-temps.

### 5.7 `git pull` — récupérer le travail des autres

```bash
# Récupérer et intégrer la branche suivie
git pull

# Variante plus sûre : échouer si les historiques ont divergé,
# plutôt que de créer un merge inattendu
git pull --ff-only

# Récupérer sans modifier vos fichiers (puis inspecter)
git fetch origin
git log --oneline HEAD..origin/main
```

| Commande | Récupère | Modifie vos fichiers | Quand l'utiliser |
| --- | --- | --- | --- |
| `git fetch` | Oui | Non | Pour voir ce qui a changé avant d'intégrer |
| `git pull` | Oui | Oui (merge ou rebase) | Pour mettre à jour votre branche |
| `git pull --ff-only` | Oui | Oui, seulement si avance rapide | La valeur sûre au quotidien |

💡 **Prenez l'habitude de faire `git pull` avant de commencer à travailler**, et avant de pousser. Cela réduit fortement les conflits.

### 5.8 Exemple complet — une journée de data analyst

Contexte : vous travaillez sur un projet d'analyse des ventes. Vous voulez ajouter un graphique mensuel.

```bash
# --- MATIN : se mettre à jour ---
cd ~/Documents/Projets/analyse-ventes
git status                      # je vérifie que je n'ai rien en cours
git pull --ff-only              # je récupère les éventuels changements

# --- TRAVAIL : je modifie mes fichiers dans VS Code ---
# notebooks/analyse_ventes.ipynb  (nouveau graphique)
# src/nettoyage.py                (petite correction)

# --- JE REGARDE CE QUE J'AI FAIT ---
git status                      # quels fichiers ont changé ?
git diff                        # le détail des modifications

# --- JE PRÉPARE ET J'ENREGISTRE ---
git add notebooks/analyse_ventes.ipynb src/nettoyage.py
git diff --cached               # relecture finale : aucun secret, aucun déchet
git commit -m "feat: ajoute le graphique des ventes mensuelles"

# --- JE PUBLIE ---
git push
```

Si vous travaillez sur une branche dédiée (recommandé, voir chapitre 6) :

```bash
git switch -c feat/graphique-mensuel
# ... travail, add, commit ...
git push -u origin feat/graphique-mensuel
# Puis ouvrir une Pull Request sur GitHub
```

### 5.9 Les commandes de tous les jours

| Besoin | Commande |
| --- | --- |
| Voir l'état | `git status` |
| Voir les modifications | `git diff` |
| Préparer un fichier | `git add fichier` |
| Enregistrer | `git commit -m "type: message"` |
| Publier | `git push` |
| Récupérer | `git pull --ff-only` |
| Voir l'historique | `git log --oneline --graph -10` |
| Changer de branche | `git switch nom` |
| Créer une branche | `git switch -c nom` |

## 6. Les branches

### 6.1 Pourquoi utiliser des branches

Une branche est une **ligne de travail indépendante**. Vous pouvez y modifier, casser, expérimenter : la branche `main` reste intacte. Une fois le travail terminé et validé, vous fusionnez la branche dans `main`.

> **Analogie.** `main` est la version publiée d'un livre. Une branche est un **brouillon** : vous écrivez, raturez, réécrivez, puis vous intégrez proprement le chapitre final.

Utilisations typiques :

- développer une fonctionnalité sans perturber les autres ;
- corriger un bug urgent sans embarquer le travail en cours ;
- préparer une version de démonstration pour un portfolio ;
- faire relire son code avant intégration (via une Pull Request).

### 6.2 Les commandes essentielles

```bash
# Lister les branches locales (* = branche courante)
git branch

# Lister les branches locales ET distantes
git branch -a

# Créer une branche et basculer dessus immédiatement
git switch -c feat/nouvelle-fonctionnalite

# Basculer sur une branche existante
git switch main

# Ancienne syntaxe encore très répandue (équivalent)
git checkout main

# Voir la branche courante seulement
git branch --show-current

# Renommer la branche courante
git branch -m nouveau-nom

# Supprimer une branche locale déjà fusionnée
git branch -d feat/nouvelle-fonctionnalite

# Forcer la suppression (si le travail n'a pas été fusionné)
git branch -D feat/nouvelle-fonctionnalite

# Supprimer la branche distante (après fusion de la PR, en général via GitHub)
git push origin --delete feat/nouvelle-fonctionnalite
```

⚠️ **Ne supprimez pas une branche dont le travail n'a pas été fusionné** sans être sûr de vous. En cas de doute, `git branch -d` refuse : c'est une protection, pas un bug.

### 6.3 Nommer ses branches

Un nom de branche doit dire **ce qu'on y fait**. Utilisez des minuscules, des tirets, pas d'espaces, pas d'accents de préférence, et **jamais d'information confidentielle** (nom de client, mot de passe, numéro de ticket sensible).

| Préfixe | Usage | Exemple |
| --- | --- | --- |
| `feat/` | Nouvelle fonctionnalité | `feat/export-csv` |
| `fix/` | Correction de bug | `fix/42-division-zero` |
| `docs/` | Documentation | `docs/guide-installation` |
| `refactor/` | Réorganisation sans changement de comportement | `refactor/nettoyage-config` |
| `test/` | Ajout ou correction de tests | `test/fichier-vide` |
| `chore/` | Maintenance, dépendances, outillage | `chore/maj-dependances` |
| `hotfix/` | Correction urgente en production | `hotfix/1.8.1` |

❌ À éviter : `test`, `nouveau`, `branche1`, `modifs`, `gaelle`, `tmp`.

### 6.4 Fusionner une branche en local

```bash
# 1. Se placer sur la branche de destination
git switch main

# 2. Se mettre à jour
git pull --ff-only

# 3. Fusionner la branche terminée
git merge feat/graphique-mensuel

# 4. Publier le résultat
git push
```

Deux cas de figure :

- **Avance rapide** (*fast-forward*) : `main` n'a pas bougé depuis la création de la branche. Git déplace simplement le pointeur, sans commit supplémentaire.
- **Fusion à trois points** (*three-way merge*) : `main` a avancé. Git crée un commit de fusion. Pour forcer un commit de fusion même en avance rapide (utile pour garder la trace d'une PR) :

```bash
git merge --no-ff feat/graphique-mensuel
```

En cas de conflit, Git s'arrête et vous demande de trancher : voir le chapitre 8.5.

### 6.5 Le workflow GitHub Flow

C'est le flux de travail le plus simple et le plus répandu, parfait pour débuter.

1. `main` reste **toujours fonctionnelle** et protégée.
2. On crée une **branche courte** à partir de `main` à jour.
3. On fait des **commits petits et cohérents**.
4. On **pousse** la branche et on ouvre une **Pull Request**.
5. On traite les **retours** et on attend les **contrôles automatiques**.
6. On **fusionne** (merge ou squash), puis on **supprime la branche**.

```text
main      ──●──────────────●────────────●──▶
              \            /            /
feat/x         ●──●──●────●            /
                                      /
fix/y                                 ●──●
```

## 7. Les Pull Requests

### 7.1 Définition d'une Pull Request

Une **Pull Request** (PR, parfois « demande de fusion ») est une proposition : « voici ma branche, voici ce qu'elle change, est-ce que je peux l'intégrer dans `main` ? »

Elle permet :

- de **voir le diff** complet avant fusion ;
- de **discuter** ligne par ligne ;
- de **faire relire** par un collègue ;
- de lancer des **tests automatiques** ;
- de garder une **trace** de la décision et du pourquoi.

✅ Même en solo, ouvrir une PR est une excellente habitude : elle vous force à relire votre travail et documente vos choix.

### 7.2 Créer une Pull Request, pas à pas

**1. Pousser sa branche** (si ce n'est pas déjà fait) :

```bash
git status
git add .
git commit -m "feat: ajoute le graphique mensuel"
git push -u origin feat/graphique-mensuel
```

**2. Sur GitHub**, un bandeau jaune apparaît souvent : **Compare & pull request**. Sinon, onglet **Pull requests** → **New pull request**.

**3. Choisir les branches** :

- **base** : la branche de destination, en général `main` ;
- **compare** : votre branche, `feat/graphique-mensuel`.

Vérifiez le diff affiché : uniquement vos modifications, pas de fichier parasite.

**4. Rédiger un titre clair** (même convention que les commits) et une description utile.

**5. Créer** : **Create pull request**.

**6. Suivre les contrôles** en bas de la PR : tests, lint, build. Un ✅ vert signifie que tout est passé ; un ❌ rouge demande une correction.

### 7.3 Une bonne description de Pull Request

| Rubrique | Contenu attendu |
| --- | --- |
| **Contexte** | Quel besoin, quel problème, quel lien vers une issue (`Closes #12`). |
| **Solution** | Ce qui a été fait, et pourquoi cette approche. |
| **Vérifications** | Commandes lancées et résultats réels (« tests : 42 passés »). |
| **Impact** | Risques, compatibilité, migration, limites connues. |
| **Visuel** | Capture d'écran si l'interface change. |

Exemple :

```markdown
## Contexte
Le tableau de bord n'affiche que le total annuel. Les utilisateurs demandent
une vue mensuelle pour repérer les pics d'activité. Closes #42.

## Solution
- Ajout d'un graphique en barres dans `notebooks/analyse_ventes.ipynb`
- Agrégation mensuelle dans `src/agregation.py`
- Test sur un jeu de données vide

## Vérifications
- [x] `pytest -q` → 12 tests passés
- [x] Vérification manuelle sur les données 2024 et 2025
- [x] Aucun fichier de données ajouté au dépôt

## Impact
Aucune migration nécessaire. Les exports CSV existants restent compatibles.
```

💡 Un modèle prêt à copier se trouve dans `modeles/pull_request_template.md`, et dans l'annexe B de ce guide.

### 7.4 Revue et corrections

- Un relecteur commente des lignes, propose des suggestions, demande des changements.
- Vous corrigez **sur la même branche**, puis `git push` : la PR se met à jour **automatiquement**, pas besoin d'en créer une nouvelle.
- Répondez aux commentaires, marquez-les comme résolus (**Resolve conversation**) quand c'est réglé.
- Quand tout est validé, le bouton **Merge pull request** devient actif.

✅ **Ne prenez pas les remarques personnellement.** Une revue porte sur le code, pas sur la personne. Et réciproquement : soyez précis, bienveillant et factuel quand vous relisez.

### 7.5 Fusionner et nettoyer

Trois stratégies principales :

| Stratégie | Effet | Quand l'utiliser |
| --- | --- | --- |
| **Merge commit** | Conserve tous les commits et ajoute un commit de fusion | Historique détaillé, équipe qui veut voir la topologie |
| **Squash and merge** | Regroupe tous les commits de la branche en **un seul** | Branche avec beaucoup de petits commits « wip » |
| **Rebase and merge** | Rejoue les commits sur `main`, sans commit de fusion | Historique linéaire, commits déjà propres |

Le choix dépend de la convention du projet. En cas de doute, **demandez** ou lisez `CONTRIBUTING.md`.

Après la fusion :

```bash
# 1. Revenir sur main
git switch main

# 2. Récupérer la fusion
git pull --ff-only

# 3. Supprimer la branche locale devenue inutile
git branch -d feat/graphique-mensuel

# 4. Nettoyer les références distantes supprimées
git fetch --prune
```

Sur GitHub, cliquez sur **Delete branch** après la fusion : cela évite d'accumuler des branches mortes.

### 7.6 Cas particuliers utiles

- **Brouillon** : créez la PR en **Draft** pour signaler « pas encore prêt à relire ». Cliquez ensuite sur **Ready for review**.
- **PR depuis un fork** : la branche source appartient à votre fork, la cible au dépôt original.
- **Petites corrections** : sur GitHub, l'édition directe d'un fichier propose de créer une branche et une PR en quelques clics. Pratique pour corriger une faute dans un README.
- **PR en solo** : ouvrez-la quand même, relisez le diff, puis fusionnez. Vous garderez un historique clair.

## 8. Collaborer sur un projet

### 8.1 Les niveaux d'accès GitHub

| Rôle | Peut lire | Peut proposer des PR | Peut pousser sur le dépôt | Peut gérer les paramètres |
| --- | --- | --- | --- | --- |
| **Read** | Oui | Non (mais peut forker) | Non | Non |
| **Triage** | Oui | Oui | Non | Partiellement (issues) |
| **Write** | Oui | Oui | Oui | Non |
| **Maintain** | Oui | Oui | Oui | Partiellement |
| **Admin** | Oui | Oui | Oui | Oui |

✅ **Principe du moindre privilège** : donnez le niveau minimal nécessaire. Un contributeur occasionnel n'a pas besoin d'être admin.

### 8.2 Inviter un collaborateur

1. Sur la page du dépôt : **Settings**.
2. Menu de gauche : **Collaborators** (ou **Access** selon l'interface).
3. **Add people**, saisissez le nom d'utilisateur ou l'e-mail.
4. Choisissez le rôle (**Write** suffit généralement).
5. L'invité reçoit une notification et doit accepter.

Pour un projet de groupe, une **organisation** GitHub est souvent plus propre : elle permet de gérer des équipes et des droits par dépôt.

### 8.3 Travailler à plusieurs sur le même dépôt

Quelques règles simples évitent l'essentiel des problèmes :

1. **Toujours `git pull` avant de commencer** et avant de pousser.
2. **Une branche par sujet**, jamais de travail direct sur `main` quand on est plusieurs.
3. **Des commits petits et fréquents** : les conflits sont plus faciles à résoudre.
4. **Se répartir les fichiers** quand c'est possible : deux personnes sur le même fichier au même moment, c'est un conflit garanti.
5. **Communiquer** : « je touche à `nettoyage.py` cet après-midi » évite bien des dégâts.
6. **Ne pas pousser de secrets**, même sur un dépôt privé.
7. **Relire avant de fusionner** : une PR, même rapide, vaut mieux qu'une surprise.

### 8.4 Fork et upstream

Le **fork** sert quand vous n'avez **pas** le droit d'écrire sur un dépôt (projet open source, dépôt d'un formateur).

```bash
# 1. Sur GitHub, bouton « Fork » en haut à droite du dépôt original.
#    Vous obtenez : https://github.com/VOTRE_COMPTE/depot.git

# 2. Cloner VOTRE fork
git clone https://github.com/VOTRE_COMPTE/depot.git
cd depot

# 3. Ajouter le dépôt original comme second remote, nommé « upstream »
git remote add upstream https://github.com/ORIGINAL/depot.git

# 4. Vérifier les deux remotes
git remote -v
# origin    .../VOTRE_COMPTE/depot.git
# upstream  .../ORIGINAL/depot.git

# 5. Se tenir à jour : récupérer upstream et mettre à jour votre main
git fetch upstream
git switch main
git merge --ff-only upstream/main
git push origin main

# 6. Travailler sur une branche
git switch -c fix/typo-readme

# 7. Pousser vers VOTRE fork
git push -u origin fix/typo-readme

# 8. Ouvrir la PR depuis GitHub : base = dépôt original, compare = votre fork
```

💡 Sur GitHub, le bouton **Sync fork** met votre fork à jour en un clic, sans ligne de commande.

### 8.5 Résoudre un conflit, pas à pas

Un conflit survient quand **deux personnes modifient les mêmes lignes** du même fichier, ou quand une branche supprime un fichier que l'autre modifie. Git ne peut pas choisir à votre place : il vous montre les deux versions.

**Étape 1 — Constater**

```bash
git status
# Les fichiers en conflit apparaissent sous « Unmerged paths »
```

**Étape 2 — Ouvrir le fichier**

Git insère des marqueurs :

```python
def calculer_total(prix, quantite):
<<<<<<< HEAD
    # Votre version (la branche courante)
    return prix * quantite
=======
    # La version entrante (la branche fusionnée)
    return prix * quantite * (1 - remise)
>>>>>>> feat/remise
```

- Entre `<<<<<<< HEAD` et `=======` : **votre** version.
- Entre `=======` et `>>>>>>>` : la **version entrante**.
- Les marqueurs eux-mêmes **doivent disparaître**.

**Étape 3 — Choisir le résultat**

Vous éditez le fichier pour produire la version correcte, par exemple :

```python
def calculer_total(prix, quantite, remise=0):
    return prix * quantite * (1 - remise)
```

Il n'est pas obligatoire de garder l'une des deux versions : le bon résultat est parfois un mélange des deux, ou une troisième solution.

**Étape 4 — Valider**

```bash
git status                  # vérifier qu'il ne reste aucun fichier en conflit
git diff                    # relire
git add src/calculs.py      # marquer comme résolu
git commit                  # terminer la fusion (message pré-rempli)
# OU, si vous étiez en rebase :
git rebase --continue
```

**Étape 5 — Vérifier**

Lancez vos tests, ouvrez l'application, relisez le fichier. Un conflit mal résolu peut compiler tout en étant faux.

**Si vous paniquez :**

```bash
# Annuler la fusion en cours et revenir à l'état d'avant
git merge --abort

# Annuler un rebase en cours
git rebase --abort

# Voir où on en est
git status
```

⚠️ **Ne supprimez jamais les marqueurs au hasard** en espérant que ça passe. Prenez le temps de comprendre les deux versions.

### 8.6 Bonnes pratiques de collaboration

- **Petites PR** : une PR de 50 lignes est relue ; une PR de 2 000 lignes est acceptée les yeux fermés, donc mal relue.
- **Titres explicites** : « fix: corrige le fuseau horaire des exports » plutôt que « fix ».
- **Captures d'écran** pour tout changement visuel.
- **Lien vers l'issue** : `Closes #12` ferme automatiquement l'issue à la fusion.
- **Ne pas mélanger** refonte de style et changement de comportement dans la même PR.
- **Répondre aux commentaires**, même par « corrigé » : cela montre que la revue a été lue.

## 9. Les bonnes pratiques Git

C'est le chapitre à relire régulièrement. Une bonne pratique n'est pas une règle pour faire joli : elle évite des erreurs coûteuses et rend le travail des autres (et le vôtre, dans six mois) plus simple.

### 9.1 Un commit = une idée

Un commit doit pouvoir être **compris**, **relu** et **annulé** seul. Si votre message a besoin de « et », c'est peut-être deux commits.

```text
✅ feat: ajoute le filtre par région
✅ fix: corrige le total quand le panier est vide
✅ docs: explique l'installation sous Windows

❌ feat: filtre par région + correction du total + mise à jour du README
```

**Pourquoi ?**

- On peut annuler une correction sans annuler la fonctionnalité.
- La revue de code est plus rapide.
- L'historique raconte une histoire compréhensible.

💡 Si vous avez déjà tout mélangé, `git add -p` permet de sélectionner des morceaux de fichiers et de faire plusieurs commits propres.

### 9.2 Écrire un bon message de commit

**Les sept règles**

1. Un sujet court (50 caractères environ), à l'impératif ou au présent.
2. Une ligne vide entre le sujet et le corps.
3. Le corps explique **pourquoi**, pas seulement **quoi** (72 caractères par ligne).
4. Pas de point final ; une majuscule au début seulement si le projet n'utilise pas de préfixe.
5. Un préfixe de type (`feat`, `fix`, `docs`…) si le projet suit la convention.
6. Pas de message vide, pas de « update », pas de « wip ».
7. Référencer l'issue si elle existe : `Closes #42`.

**La convention Conventional Commits**

| Préfixe | Signification | Exemple |
| --- | --- | --- |
| `feat` | Nouvelle fonctionnalité | `feat: ajoute l'export Excel` |
| `fix` | Correction de bug | `fix: évite le doublon à la reprise` |
| `docs` | Documentation | `docs: précise la configuration locale` |
| `style` | Formatage, sans changement de logique | `style: applique ruff format` |
| `refactor` | Réorganisation du code | `refactor: extrait la validation` |
| `test` | Tests | `test: couvre le fichier vide` |
| `chore` | Maintenance, dépendances | `chore: met à jour pandas` |
| `perf` | Performance | `perf: indexe la colonne date` |
| `ci` | Intégration continue | `ci: ajoute Python 3.13` |
| `build` | Système de build, dépendances | `build: passe à uv` |

✅ **La convention n'est utile que si l'équipe l'a adoptée.** Vérifiez `CONTRIBUTING.md`. Sinon, un message clair sans préfixe vaut mieux qu'un préfixe inventé.

**Exemple avec corps de message**

```bash
git commit -m "fix: corrige le calcul de la TVA" -m "Le taux était appliqué deux fois aux lignes négatives, ce qui produisait des totaux faux sur les avoirs.

Ajout d'un test de non-régression sur trois cas limites.
Closes #128."
```

### 9.3 Les dix règles d'or

1. **Committez souvent, poussez régulièrement.** Un commit n'a de valeur que s'il existe.
2. **Ne versionnez jamais un secret** (mot de passe, clé API, jeton, `.env`).
3. **Relisez `git diff --cached` avant chaque commit.**
4. **Un commit = un changement cohérent.**
5. **Toujours `git pull` avant de commencer** et avant de pousser.
6. **Une branche par sujet**, avec un nom explicite.
7. **Ne forcez jamais un push sur une branche partagée.**
8. **Écrivez des messages pour les humains**, pas pour la machine.
9. **Ajoutez un `.gitignore` dès le premier commit.**
10. **Quand un doute existe, sauvegardez avant d'exécuter une commande destructive.**

### 9.4 Ce qu'il ne faut jamais versionner

| À ne pas versionner | Pourquoi | À la place |
| --- | --- | --- |
| `.env`, clés, jetons | Fuite de sécurité immédiate | `.env.example` + gestionnaire de secrets |
| Mots de passe, certificats privés | Idem | Coffre-fort / variables d'environnement |
| `.venv/`, `node_modules/` | Volumineux, reproductible | `requirements.txt`, `package.json` |
| `__pycache__/`, `*.pyc` | Généré automatiquement | `.gitignore` |
| Données brutes volumineuses | Dépôt lent, quota GitHub | Stockage externe, échantillon anonymisé |
| Données personnelles (RGPD) | Illégal sans base légale | Anonymisation, stockage sécurisé |
| Fichiers de build (`dist/`, `build/`) | Régénérables | Publier une release si besoin |
| `.DS_Store`, `Thumbs.db` | Spécifiques à l'OS | `.gitignore` |
| Fichiers d'IDE personnels | Propres à chacun | `.gitignore` (sauf config partagée) |
| Sorties de notebooks | Volumineuses, illisibles en diff | Nettoyer avant commit (voir 11.2) |
| Gros binaires (vidéos, PDF lourds) | Git n'est pas fait pour ça | Git LFS ou stockage dédié |

### 9.5 À quelle fréquence committer et pousser

**Committer** : dès qu'un changement forme un ensemble cohérent. Pas besoin d'attendre la fin de la journée, ni que tout fonctionne parfaitement — mais évitez de committer du code cassé sur `main`.

**Pousser** : au moins une fois par jour travaillé, et **avant de quitter votre poste**. Un commit uniquement local n'est pas sauvegardé ailleurs : un disque qui tombe, et tout disparaît.

✅ **La règle simple** : si vous seriez embêté de perdre ce que vous venez de faire, committez. Si vous seriez embêté de perdre votre ordinateur, poussez.

### 9.6 Bien utiliser `.gitignore`

`.gitignore` liste les fichiers que Git doit **ignorer**. Il se place à la racine du dépôt et **se versionne**.

```text
# --- Python ---
.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/

# --- Secrets et configuration locale ---
.env
.env.*
!.env.example

# --- Données et sorties ---
data/raw/*
!data/raw/.gitkeep
data/processed/
outputs/

# --- Notebooks ---
.ipynb_checkpoints/

# --- Systèmes et éditeurs ---
.DS_Store
Thumbs.db
.vscode/
.idea/

# --- Build ---
build/
dist/
*.egg-info/
```

**Règles à connaître**

- Un motif sans slash s'applique à tous les niveaux : `*.log` ignore tous les `.log`.
- Un slash final cible un dossier : `build/`.
- Le point d'exclamation annule une règle : `!.env.example` réintègre ce fichier.
- **Une règle ajoutée après coup ne retire pas du suivi un fichier déjà commité.** Il faut faire `git rm --cached fichier` (voir 10.3).
- Pour les préférences purement personnelles, utilisez `.git/info/exclude` ou un fichier global : `git config --global core.excludesfile ~/.gitignore_global`.

⚠️ **Ne copiez pas un `.gitignore` trouvé sur Internet sans le lire** : il pourrait masquer un fichier nécessaire au projet.

Pour diagnostiquer :

```bash
# Pourquoi ce fichier est-il ignoré ?
git check-ignore -v chemin/du/fichier

# Lister les fichiers ignorés
git status --ignored
```

### 9.7 Protéger ses secrets

**La règle absolue** : un secret ne doit **jamais** entrer dans l'historique Git. Un dépôt privé n'est pas un coffre-fort, et supprimer un secret dans un commit ultérieur ne le retire **ni de l'historique, ni des clones, ni des caches**.

**Le bon réflexe : le fichier `.env.example`**

```text
# .env.example — versionné, avec des valeurs FICTIVES
API_BASE_URL=https://api.example.test
API_TOKEN=remplacez-moi
DATABASE_URL=postgresql://user:password@localhost:5432/mabase
LOG_LEVEL=INFO
```

Le vrai `.env` reste local et ignoré. Chaque nouveau contributeur copie le modèle :

```bash
cp .env.example .env
# puis renseigne ses propres valeurs, jamais versionnées
```

**Si un secret a fuité** (même une minute, même sur un dépôt privé) :

1. **Révoquez-le immédiatement** dans le service concerné (GitHub, AWS, Stripe…).
2. **Générez-en un nouveau** et mettez-le à jour dans votre gestionnaire de secrets.
3. **Vérifiez les journaux** d'utilisation pour détecter un usage frauduleux.
4. **Retirez-le du code** et ajoutez le fichier au `.gitignore`.
5. **Nettoyez l'historique** si nécessaire (`git filter-repo`, BFG Repo-Cleaner), en coordination avec l'équipe : cela réécrit des commits et casse les clones existants.
6. **Prévenez** le responsable sécurité ou le mainteneur du dépôt.

✅ Activez **GitHub Secret Scanning** et la **push protection** dans les paramètres du dépôt ou de l'organisation : GitHub bloque alors les pushes contenant un secret reconnu.

### 9.8 Un README qui donne envie

Le README est la **page d'accueil** du dépôt. C'est la première chose que voit un recruteur, un collègue ou votre futur vous.

**Structure recommandée**

````markdown
# Nom du projet

Une phrase qui explique ce que fait le projet, pour qui, et pourquoi.

![Capture ou badge](lien)

## Aperçu
Ce que l'on voit / ce que ça produit.

## Fonctionnalités
- ...
- ...

## Prérequis
Python 3.12, pandas, ...

## Installation
```bash
git clone ...
cd ...
python -m venv .venv
pip install -r requirements.txt
```

## Utilisation
```bash
python src/main.py
```

## Structure du projet
```text
...
```

## Tests
```bash
pytest -q
```

## Contribution
Voir CONTRIBUTING.md.

## Licence
MIT — voir LICENSE.
````

✅ **Pour un portfolio** : ajoutez une capture d'écran ou un GIF, un lien vers la démo, et une phrase sur ce que **vous** avez appris ou réalisé. Un README soigné vaut souvent plus que le code lui-même aux yeux d'un recruteur.

### 9.9 Structurer son dépôt

```text
mon-projet/
├── README.md               # présentation, installation, usage
├── LICENSE                 # conditions de réutilisation
├── .gitignore              # fichiers exclus
├── .gitattributes          # fins de ligne, binaires
├── CONTRIBUTING.md         # comment contribuer
├── requirements.txt        # dépendances Python
├── src/                    # code source
│   └── mon_projet/
├── tests/                  # tests automatisés
├── docs/                   # documentation
├── scripts/                # scripts utilitaires
├── data/                   # données (souvent ignorées)
└── .github/
    ├── workflows/          # GitHub Actions
    └── pull_request_template.md
```

**Principes**

- Ce qui est **nécessaire pour installer et lancer** le projet est à la racine.
- Le **code** dans `src/`, les **tests** dans `tests/`, la **documentation** dans `docs/`.
- Les **données** et **sorties** ne sont pas versionnées par défaut.
- Pas de fichiers personnels, de brouillons ou d'archives à la racine.

## 10. Les fichiers indispensables d'un dépôt

| Fichier | Rôle | Obligatoire ? |
| --- | --- | --- |
| `README.md` | Présentation, installation, utilisation | ✅ Oui, toujours |
| `.gitignore` | Exclure les fichiers indésirables | ✅ Oui, dès le début |
| `LICENSE` | Conditions de réutilisation | ✅ Recommandé pour un dépôt public |
| `.gitattributes` | Fins de ligne, fichiers binaires, règles de fusion | Recommandé en équipe |
| `CONTRIBUTING.md` | Comment proposer une contribution | Recommandé dès qu'il y a des contributeurs |
| `CODE_OF_CONDUCT.md` | Règles de comportement | Recommandé pour un projet ouvert |
| `SECURITY.md` | Comment signaler une vulnérabilité | Recommandé pour un projet public |
| `.editorconfig` | Réglages d'édition cohérents | Optionnel |
| `CHANGELOG.md` | Historique des versions | Optionnel |
| `.env.example` | Modèle de configuration locale | Recommandé si le projet a des secrets |
| `requirements.txt` / `pyproject.toml` | Dépendances | ✅ Oui en Python |

💡 GitHub propose ces fichiers automatiquement à la création d'un dépôt : cochez « Add a README », « Add .gitignore », « Choose a license ». Vous pouvez aussi les ajouter plus tard via **Add file → Create new file**.

## 11. Organiser un projet de data analyst sur GitHub

Cette section adapte les bonnes pratiques au métier de data analyst : notebooks, jeux de données, scripts de nettoyage, rapports.

### 11.1 Une arborescence type

```text
analyse-ventes/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md           # décrit les sources, la fraîcheur, la sensibilité
│   ├── raw/                # données brutes — souvent ignorées
│   │   └── .gitkeep        # garde le dossier dans Git même s'il est vide
│   └── processed/          # données transformées — ignorées
├── notebooks/
│   ├── 01_exploration.ipynb
│   └── 02_analyse.ipynb
├── src/
│   ├── __init__.py
│   ├── nettoyage.py
│   └── indicateurs.py
├── reports/
│   └── figures/
├── tests/
│   └── test_nettoyage.py
└── scripts/
    └── run_pipeline.py
```

**Pourquoi séparer `notebooks/` et `src/` ?** Un notebook est excellent pour explorer, mais difficile à tester et à relire. Le code réutilisable (nettoyage, calculs) va dans `src/` ; le notebook l'importe. C'est plus propre et plus professionnel.

### 11.2 Gérer les notebooks Jupyter

Les notebooks posent deux problèmes : les **sorties** (images, tableaux) gonflent le fichier, et le format JSON produit des diffs illisibles.

**Bonnes pratiques**

1. **Nettoyer les sorties avant de committer.** Dans Jupyter : *Cell → All Output → Clear*. Ou automatiquement avec `nbstripout` :

```bash
# Installer une fois
pip install nbstripout

# Activer le filtre dans le dépôt : les sorties sont retirées à chaque commit
nbstripout --install
```

2. **Exécuter les cellules dans l'ordre** avant de publier : un notebook dont les cellules ont été lancées en désordre donne des résultats irreproductibles.

3. **Versionner les données d'exemple** si elles sont petites et anonymisées, jamais les données réelles volumineuses.

4. **Documenter** l'objectif de chaque notebook en première cellule Markdown.

5. **Éviter les chemins absolus** (`C:\Users\...`) : utilisez des chemins relatifs au projet.

### 11.3 Gérer les données

| Type de données | Dans Git ? | Où ? |
| --- | --- | --- |
| Petit échantillon anonymisé (< 1 Mo) | Oui, éventuellement | `data/sample/` |
| Données brutes complètes | Non | Stockage interne, S3, drive d'équipe |
| Données personnelles | **Jamais** | Stockage conforme RGPD, accès restreint |
| Résultats intermédiaires | Non | `data/processed/`, ignoré |
| Figures et rapports finaux | Oui, si légers | `reports/` |

✅ **Documentez toujours la provenance** dans `data/README.md` : source, date d'extraction, période couverte, transformations, niveau de sensibilité.

💡 Pour de gros fichiers malgré tout nécessaires, utilisez **Git LFS** (`git lfs track "*.csv"`), ou un outil comme **DVC**. Mais demandez-vous d'abord si le fichier doit vraiment être dans Git.

### 11.4 Dépendances et environnement Python

```bash
# 1. Créer un environnement virtuel isolé (une fois par projet)
python -m venv .venv

# 2. L'activer
# Windows PowerShell :
.venv\Scripts\Activate.ps1
# macOS / Linux :
source .venv/bin/activate

# 3. Mettre pip à jour
python -m pip install --upgrade pip

# 4. Installer les dépendances déclarées
pip install -r requirements.txt
```

Exemple de `requirements.txt` :

```text
pandas>=2.2,<3
numpy>=1.26,<3
matplotlib>=3.8,<4
jupyterlab>=4.0,<5
python-dotenv>=1.0,<2
pytest>=8.0,<9
```

⚠️ **`pip freeze > requirements.txt` n'est pas une bonne pratique par défaut** : cela enregistre **tout** l'environnement, y compris les dépendances transitives et vos outils personnels. Déclarez les dépendances directes, avec des versions bornées.

✅ Le dossier `.venv/` doit être dans le `.gitignore`. Un environnement virtuel n'est jamais versionné : il se recrée avec `requirements.txt`.

### 11.5 Exemple de README pour un projet data

````markdown
# Analyse des ventes 2024

Analyse exploratoire des ventes d'une chaîne de magasins, avec nettoyage
des données, indicateurs mensuels et visualisations.

## Aperçu
![Graphique des ventes mensuelles](reports/figures/ventes_mensuelles.png)

## Questions traitées
- Quels mois concentrent les pics de ventes ?
- Quelles régions progressent le plus ?
- Quels produits tirent la marge vers le bas ?

## Données
Données fictives générées pour la démonstration (voir `data/README.md`).
Aucune donnée personnelle ou réelle n'est incluse.

## Installation
```bash
python -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Utilisation
```bash
jupyter lab notebooks/01_exploration.ipynb
python scripts/run_pipeline.py
```

## Résultats
- Les ventes culminent en décembre (+32 % vs moyenne annuelle).
- La région Sud progresse de 18 % sur l'année.

## Compétences mobilisées
Python, pandas, matplotlib, nettoyage de données, visualisation, Git.
````

## 12. Automatiser avec GitHub Actions

### 12.1 À quoi ça sert

**GitHub Actions** exécute des tâches automatiquement sur les serveurs de GitHub : lancer les tests à chaque push, vérifier le formatage, construire la documentation, publier un site. C'est ce qu'on appelle l'**intégration continue** (CI).

Pour un débutant, un seul workflow suffit souvent : **vérifier que le code fonctionne** à chaque Pull Request.

### 12.2 Un premier workflow

Créez le fichier `.github/workflows/verifications.yml` :

```yaml
# Nom affiché dans l'onglet Actions
name: Vérifications Python

# Déclencheurs : à chaque Pull Request et à chaque push sur main
on:
  pull_request:
  push:
    branches: [main]

# Permissions minimales : lecture seule du dépôt
permissions:
  contents: read

jobs:
  tests:
    # Machine fournie par GitHub (Ubuntu, gratuit pour les dépôts publics)
    runs-on: ubuntu-latest

    steps:
      # 1. Récupérer le code du dépôt
      - uses: actions/checkout@v4

      # 2. Installer Python
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      # 3. Installer les dépendances
      - name: Installer les dépendances
        run: python -m pip install -r requirements.txt

      # 4. Vérifier que le code se compile
      - name: Compiler le code
        run: python -m compileall -q src

      # 5. Lancer les tests
      - name: Lancer les tests
        run: python -m pytest -q
```

**Ce qui se passe** : à chaque push ou PR, GitHub lance une machine, installe Python, installe les dépendances, exécute les vérifications. Un ✅ vert s'affiche dans la PR ; un ❌ rouge indique un échec, et le bouton **Details** montre les logs.

### 12.3 Bonnes pratiques CI

- **Commencer petit** : un seul job qui installe et teste. On ajoute ensuite le lint, la couverture, etc.
- **Épingler les versions des actions** (`@v4`, `@v5`) et vérifier leur mise à jour.
- **Permissions minimales** : `contents: read` suffit pour tester.
- **Ne jamais journaliser un secret** ; utiliser les **Secrets** GitHub (`${{ secrets.NOM }}`) pour les valeurs sensibles.
- **Les PR venant de forks** ont des restrictions de sécurité : ne les contournez pas.
- **Un workflow doit échouer clairement** : un test rouge doit être visible, pas noyé dans les logs.

💡 Les hooks Git locaux (`.git/hooks/`) ne sont **pas** installés par un clone et ne remplacent pas la CI. Ils complètent, ils ne protègent pas.

## 13. Sécurité

**Les réflexes de base**

- 🔐 **MFA** (double authentification) activée sur GitHub, sans exception.
- 🔑 **SSH** plutôt que mot de passe, clé privée protégée par une phrase secrète.
- 🧱 **Moindre privilège** : les bons droits, aux bonnes personnes, pour la bonne durée.
- 🕵️ **Aucun secret** dans le code, les issues, les commentaires, les logs ou les captures d'écran.
- 🧹 **Nettoyage régulier** des accès : retirez les collaborateurs partis, révoquez les jetons inutilisés.
- 🔎 **Revue avant publication** : avant de rendre un dépôt public, inspectez le code, l'historique, les issues, les licences et les données.
- 📜 **Licence explicite** : sans licence, le code n'est pas réutilisable légalement, même s'il est public.
- 🛡️ **Protection de `main`** : PR obligatoire, contrôles automatiques, approbations, blocage des force-push.

⚠️ **Un dépôt privé ne rend pas un secret inoffensif.** Les collaborateurs, les intégrations, les caches et les journaux peuvent le voir. Et passer un dépôt de privé à public expose **tout l'historique**.

✅ **Avant de publier un dépôt** : cherchez les motifs sensibles (`password`, `token`, `secret`, `api_key`), vérifiez l'historique, supprimez les fichiers inutiles, ajoutez une licence et un README.

## 14. Dépannage — les erreurs du débutant

### 14.1 Tableau de diagnostic rapide

| Message ou situation | Cause probable | Solution |
| --- | --- | --- |
| `not a git repository` | Vous n'êtes pas dans un dépôt, ou pas au bon endroit | `cd` vers le bon dossier, ou `git init` |
| `Please tell me who you are` | Identité Git non configurée | `git config --global user.name` et `user.email` |
| `Permission denied (publickey)` | Clé SSH absente ou non ajoutée à GitHub | Voir 2.6, tester `ssh -T git@github.com` |
| `Authentication failed` | Mauvais mot de passe ou jeton expiré | Utiliser un PAT ou Git Credential Manager |
| `failed to push some refs` | GitHub a des commits que vous n'avez pas | `git pull --ff-only`, résoudre, puis `git push` |
| `non-fast-forward` | Historiques divergents | `git pull`, résoudre les conflits |
| `CONFLICT (content)` | Deux modifications sur les mêmes lignes | Voir 8.5 |
| `detached HEAD` | Vous êtes sur un commit, pas sur une branche | `git switch main` ou créer une branche |
| `Your local changes would be overwritten` | Modifications non enregistrées | Committer ou `git stash` avant de changer de branche |
| `nothing to commit` | Rien dans la zone de préparation | `git add` d'abord |
| `fatal: remote origin already exists` | `origin` déjà configuré | `git remote set-url origin <URL>` |
| `filename too long` (Windows) | Chemins trop longs | `git config --global core.longpaths true` |
| Fichier ignoré qui apparaît quand même | Déjà suivi par Git | `git rm --cached fichier` |
| Toutes les lignes modifiées sans raison | Fins de ligne | `.gitattributes` + `core.autocrlf` |
| `error: insufficient permission` | Droits insuffisants sur le dépôt | Demander le rôle *Write* |

### 14.2 Les cas détaillés

**« J'ai commité un fichier que je ne voulais pas »**

```bash
# Le retirer du dernier commit mais le garder sur le disque
git rm --cached fichier_indesirable
git commit --amend --no-edit

# Ajouter le motif au .gitignore pour éviter la récidive
echo "fichier_indesirable" >> .gitignore
git add .gitignore
git commit -m "chore: ignore un fichier local"
```

**« J'ai commité un secret »**

Ne vous contentez pas de le supprimer au commit suivant : **révoquez-le d'abord** (voir 9.7). Ensuite, si le commit n'est pas poussé, `git commit --amend` suffit. S'il est poussé, il faut réécrire l'historique (`git filter-repo`) et prévenir l'équipe.

**« Je veux annuler mon dernier commit »**

```bash
# Garder les modifications dans les fichiers, retirer le commit
git reset --soft HEAD~1

# Garder les modifications mais les sortir de l'index aussi
git reset HEAD~1

# Tout annuler, y compris les modifications (DANGEREUX)
git reset --hard HEAD~1

# Commit déjà poussé : créer un commit inverse, plus sûr
git revert <identifiant_du_commit>
```

⚠️ `git reset --hard` **détruit** les modifications non enregistrées. Sauvegardez avant.

**« J'ai perdu mon travail »**

```bash
# La machine à remonter le temps de Git : tout ce que HEAD a connu
git reflog

# Retrouver un commit perdu et créer une branche dessus
git switch -c recup-mon-travail <identifiant_trouvé>
```

Le reflog conserve les déplacements de HEAD pendant environ 90 jours. C'est souvent le sauveur.

**« Je suis sur la mauvaise branche »**

```bash
# Les modifications ne sont pas commitées : les emporter sur une nouvelle branche
git switch -c la-bonne-branche

# Elles sont commitées : déplacer le commit
git switch la-bonne-branche
git cherry-pick <identifiant_du_commit>
git switch la-mauvaise-branche
git reset --hard HEAD~1
```

**« Je dois changer de branche mais mon travail n'est pas fini »**

```bash
# Mettre de côté les modifications (index et fichiers suivis)
git stash push -m "travail en cours sur le graphique"

# Voir la liste des remisages
git stash list

# Les réappliquer, puis les supprimer de la liste
git stash pop

# Ou les réappliquer en les gardant dans la liste
git stash apply
```

**« HEAD détaché »**

Vous avez fait `git checkout <commit>` ou `git checkout <tag>` : vous n'êtes plus sur une branche.

```bash
# Revenir simplement sur main
git switch main

# Ou conserver le travail fait : créer une branche ici
git switch -c sauvegarde-detached
```

**« Je veux supprimer une branche distante »**

```bash
git push origin --delete nom-de-la-branche
```

## 15. Aide-mémoire des commandes

### 15.1 Configuration

| Besoin | Commande |
| --- | --- |
| Vérifier la version | `git --version` |
| Configurer le nom | `git config --global user.name "Prénom Nom"` |
| Configurer l'e-mail | `git config --global user.email "mail@example.com"` |
| Branche par défaut | `git config --global init.defaultBranch main` |
| Voir la configuration | `git config --global --list` |
| Changer d'éditeur | `git config --global core.editor "code --wait"` |

### 15.2 Cycle quotidien

| Besoin | Commande |
| --- | --- |
| État du dépôt | `git status` |
| État compact | `git status --short` |
| Voir les modifications | `git diff` |
| Voir ce qui est préparé | `git diff --cached` |
| Préparer un fichier | `git add chemin/fichier` |
| Préparer des morceaux | `git add -p` |
| Enregistrer | `git commit -m "type: message"` |
| Publier | `git push` |
| Récupérer | `git pull --ff-only` |
| Récupérer sans intégrer | `git fetch origin` |
| Historique lisible | `git log --oneline --graph --decorate -20` |

### 15.3 Branches et fusion

| Besoin | Commande |
| --- | --- |
| Lister les branches | `git branch` |
| Créer et basculer | `git switch -c feat/nom` |
| Basculer | `git switch main` |
| Fusionner | `git merge feat/nom` |
| Supprimer une branche locale | `git branch -d feat/nom` |
| Supprimer une branche distante | `git push origin --delete feat/nom` |
| Nettoyer les références | `git fetch --prune` |

### 15.4 Remotes

| Besoin | Commande |
| --- | --- |
| Lister les remotes | `git remote -v` |
| Ajouter un remote | `git remote add origin <URL>` |
| Changer l'URL | `git remote set-url origin <URL>` |
| Supprimer un remote | `git remote remove nom` |

### 15.5 Annuler, réparer

| Besoin | Commande |
| --- | --- |
| Désindexer un fichier | `git restore --staged fichier` |
| Abandonner des modifications | `git restore fichier` |
| Corriger le dernier commit | `git commit --amend` |
| Annuler un commit public | `git revert <id>` |
| Annuler un commit local | `git reset --soft HEAD~1` |
| Mettre de côté | `git stash push -m "message"` |
| Récupérer la mise de côté | `git stash pop` |
| Historique de HEAD | `git reflog` |
| Retirer un fichier du suivi | `git rm --cached fichier` |
| Abandonner un merge | `git merge --abort` |
| Abandonner un rebase | `git rebase --abort` |

## 16. Checklist du débutant

### Avant le premier commit

- [ ] Git installé et `git --version` fonctionne.
- [ ] `user.name` et `user.email` configurés.
- [ ] Dépôt initialisé ou cloné, branche `main` identifiée.
- [ ] `README.md` présent et compréhensible.
- [ ] `.gitignore` adapté au langage et à l'OS.
- [ ] Aucun secret, aucune donnée sensible dans le dossier.
- [ ] Dépendances déclarées (`requirements.txt`).
- [ ] Licence et visibilité choisies volontairement.

### Avant chaque commit

- [ ] `git status` vérifié.
- [ ] `git diff` relu.
- [ ] `git diff --cached` relu.
- [ ] Le commit ne contient qu'une seule intention.
- [ ] Aucun fichier temporaire, build ou secret.
- [ ] Message clair, avec un préfixe si la convention le prévoit.
- [ ] Les tests ou vérifications pertinentes passent.

### Avant chaque push

- [ ] `git pull --ff-only` effectué.
- [ ] La branche est la bonne (`git branch --show-current`).
- [ ] Le commit est bien celui que je veux publier (`git log -1`).
- [ ] Aucun `--force` en vue.

### Avant chaque Pull Request

- [ ] Branche courte, à jour, limitée au sujet.
- [ ] Description : contexte, solution, vérifications, impact.
- [ ] Contrôles automatiques verts, ou échecs expliqués.
- [ ] Documentation mise à jour si nécessaire.
- [ ] Aucune donnée privée dans les fichiers, commentaires ou captures.

### Avant de rendre un dépôt public

- [ ] Aucun secret dans l'historique (`git log -p` ou outil dédié).
- [ ] Aucune donnée personnelle ou client.
- [ ] Licence présente.
- [ ] README avec capture d'écran et mode d'emploi.
- [ ] Nom de dépôt propre et professionnel.
- [ ] Description du dépôt renseignée sur GitHub.
- [ ] Branches mortes supprimées, fichiers inutiles nettoyés.

## 17. Glossaire

| Terme | Définition |
| --- | --- |
| **Branche** | Ligne de travail indépendante, créée depuis un commit. |
| **Checkout** | Ancien nom de `switch` / `restore` ; « extraire » une branche ou un commit. |
| **Cherry-pick** | Copier un commit précis sur la branche courante. |
| **CI** | Intégration continue : contrôles automatisés à chaque changement. |
| **Clone** | Copie locale complète d'un dépôt distant. |
| **Commit** | Instantané cohérent du projet, identifié par un SHA et un message. |
| **Conflit** | Deux modifications incompatibles sur les mêmes lignes ; résolution manuelle. |
| **Dépôt** | Projet et son historique ; local (`.git/`) ou distant (GitHub). |
| **Detached HEAD** | État où HEAD pointe sur un commit et non sur une branche. |
| **Diff** | Différence entre deux états de fichiers. |
| **Fast-forward** | Fusion sans commit supplémentaire, quand la cible n'a pas divergé. |
| **Fork** | Copie d'un dépôt d'autrui dans votre compte GitHub. |
| **HEAD** | Pointeur vers le commit actuellement extrait. |
| **Index** | Zone de préparation (*staging area*) du prochain commit. |
| **Issue** | Ticket de discussion : bug, idée, tâche. |
| **Main** | Branche principale par défaut depuis 2020. |
| **Merge** | Fusion de deux historiques. |
| **Origin** | Nom conventionnel du dépôt distant d'origine. |
| **Pull** | `fetch` + intégration (merge ou rebase). |
| **Pull Request** | Proposition de fusion avec discussion et validation. |
| **Push** | Publier des commits locaux vers un dépôt distant. |
| **Rebase** | Rejouer des commits sur une autre base, pour un historique linéaire. |
| **Reflog** | Journal des déplacements de HEAD, outil de récupération. |
| **Remote** | Dépôt distant nommé (`origin`, `upstream`…). |
| **SHA** | Identifiant unique d'un commit (empreinte hexadécimale). |
| **Stash** | Mise de côté temporaire de modifications non commitées. |
| **Tag** | Étiquette sur un commit, souvent une version (`v1.0.0`). |
| **Upstream** | Dépôt ou branche de référence suivie ; aussi le dépôt original d'un fork. |
| **Working tree** | Les fichiers de votre dossier de projet. |

## 18. Ressources officielles

**GitHub**

- [Qu'est-ce que GitHub ?](https://docs.github.com/fr/get-started/start-your-journey/what-is-github) — la page de référence pour comprendre la plateforme.
- [Commencer votre voyage](https://docs.github.com/fr/get-started/start-your-journey) — parcours débutant officiel.
- [Créer un dépôt](https://docs.github.com/fr/get-started/start-your-journey/creating-a-repository-for-your-project-on-github)
- [GitHub Flow](https://docs.github.com/fr/get-started/using-github/github-flow)
- [À propos des branches protégées](https://docs.github.com/fr/repositories/configuring-branches-and-merges-in-your-repository/about-protected-branches)
- [Ignorer des fichiers](https://docs.github.com/fr/get-started/getting-started-with-git/ignoring-files)
- [Supprimer des données sensibles d'un dépôt](https://docs.github.com/fr/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [Bonnes pratiques de sécurité pour GitHub Actions](https://docs.github.com/fr/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [GitHub Skills](https://skills.github.com/) — exercices interactifs gratuits.

**Git**

- [Livre Pro Git (en français)](https://git-scm.com/book/fr/v2) — la référence, gratuite.
- [Documentation officielle Git](https://git-scm.com/doc)
- [Learn Git Branching](https://learngitbranching.js.org/?locale=fr_FR) — apprendre les branches en s'amusant.
- [Conventional Commits](https://www.conventionalcommits.org/fr/v1.0.0/)
- [Choose a License](https://choosealicense.com/)

**Pour aller plus loin**

- [W3Schools Git](https://www.w3schools.com/git/) — cours progressif.
- [Real Python — Git et GitHub](https://realpython.com/python-git-github-intro/) — avec des exemples Python.
- [Shields.io](https://shields.io/) — badges pour vos README.

## Annexe A — Modèle de README

Un modèle complet, prêt à copier, se trouve dans `modeles/README_modele.md`. Version courte :

````markdown
# Nom du projet

Description en une phrase : ce que fait le projet, pour qui, pourquoi.

## Aperçu
![Capture](chemin/vers/image.png)

## Fonctionnalités
- Fonctionnalité 1
- Fonctionnalité 2

## Installation
```bash
git clone <URL>
cd <projet>
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Utilisation
```bash
python src/main.py
```

## Structure
```text
src/        code source
tests/      tests
data/       données (non versionnées)
```

## Tests
```bash
pytest -q
```

## Licence
MIT — voir LICENSE.
````

## Annexe B — Modèle de Pull Request

Copie complète dans `modeles/pull_request_template.md`.

```markdown
## Contexte
Décrivez le besoin ou le problème. Liez l'issue : Closes #...

## Solution
Expliquez ce qui a été fait et pourquoi.

## Vérifications
- [ ] Tests lancés : ...
- [ ] Vérification manuelle : ...
- [ ] Aucun secret ni donnée personnelle ajouté

## Impact
Risques, compatibilité, migration, limites.

## Visuel
Capture d'écran si l'interface change.
```

## Annexe C — Modèle de `.gitignore` Python et Data

Copie complète dans `modeles/gitignore_python.txt`.

```text
# Python
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/

# Secrets
.env
.env.*
!.env.example

# Données et sorties
data/raw/*
!data/raw/.gitkeep
data/processed/
outputs/

# Notebooks
.ipynb_checkpoints/

# OS et éditeurs
.DS_Store
Thumbs.db
.vscode/
.idea/

# Build
build/
dist/
*.egg-info/
```

## Annexe D — Modèle de messages de commit

```text
feat: ajoute le filtre par région
fix: corrige le total quand le panier est vide
docs: documente l'installation sous Windows
test: couvre le cas du fichier vide
refactor: extrait la validation dans une fonction
chore: met à jour pandas vers 2.3
perf: indexe la colonne date
ci: ajoute Python 3.13 aux tests
```

## Et maintenant

Vous avez les bases solides. Pour ancrer ces réflexes, voici un plan sur sept jours :

| Jour | Objectif |
| --- | --- |
| 1 | Installer Git, configurer l'identité et la clé SSH. |
| 2 | Créer un dépôt `memo-git`, y publier ce guide. |
| 3 | Faire trois commits propres sur un petit projet. |
| 4 | Créer une branche, modifier, fusionner. |
| 5 | Ouvrir une Pull Request, même en solo, et la relire. |
| 6 | Provoquer un conflit volontairement, puis le résoudre. |
| 7 | Publier un dépôt public soigné pour votre portfolio. |

> **Le mot de la fin.** Git s'apprend en faisant. Cassez des choses dans un dépôt d'entraînement, explorez `git reflog`, lisez vos diffs. Un dépôt bien tenu est une compétence visible : il montre votre rigueur autant que votre code.
