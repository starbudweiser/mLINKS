# mLINKS : guide d'utilisation

mLINKS ouvre vos applications, dossiers, fichiers et adresses web depuis la barre des menus de macOS ou par un raccourci clavier. Ce guide correspond à la version 1.1.7.

## Installer

1. Téléchargez la [dernière version notarisée](https://github.com/starbudweiser/mLINKS/releases/latest).
2. Décompressez-la et placez **mLINKS.app** dans Applications. Il faut macOS 14 Sonoma ou plus récent.
3. Lancez l'appli. Elle n'ouvre aucune fenêtre et n'a pas d'icône dans le Dock : un maillon apparaît dans la barre des menus.
4. Cliquez sur le maillon, puis sur **Gérer les liens…**. Ouvrir à nouveau l'appli depuis le Finder affiche la même fenêtre.

![Écran d'accueil](img/welcome-fr.png)

## Le menu

- Chaque groupe est un sous-menu, avec la couleur choisie pour son titre. S'il n'y a qu'un groupe, ses liens sont affichés directement.
- Un clic ouvre la cible. Un fichier sans application associée est montré dans le Finder.
- Avec ⌥ maintenu, le lien est affiché dans le Finder (sauf pour une adresse web).
- Un lien grisé a une cible introuvable, par exemple sur un disque débranché.
- Les liens masqués et les groupes sans lien visible n'apparaissent pas.
- En bas : mises à jour, **Gérer les liens…**, **À propos**, **Quitter**.

## La fenêtre de gestion

![Fenêtre de gestion](img/manager-fr.png)

Les groupes sont à gauche, leurs liens au centre, la fiche du lien choisi à droite.

### Groupes

- **+** crée un groupe, un double-clic le renomme.
- La pastille à côté du titre choisit sa couleur dans le menu (huit teintes ou aucune).
- Changez l'ordre en glissant ou avec les flèches.
- Le clic droit renomme ou supprime. La suppression d'un groupe qui contient des liens demande confirmation et ne touche à aucun fichier.

### Liens

- **Ajouter des liens…** : plusieurs fichiers, dossiers ou applis à la fois.
- Glisser-déposer depuis le Finder, sur la liste ou sur un groupe.
- **Adresse web…** : une adresse complète, avec `https://`.
- Ordre : glissez une ligne ou utilisez les flèches. Clic droit, **Déplacer vers**, pour changer de groupe.
- Fiche : nom, cible (**Choisir une autre cible…**), raccourci, **Afficher dans le menu**, **Ouvrir**, **Afficher dans le Finder**.
- **Supprimer ce lien** agit tout de suite, sans toucher au fichier.
- Un même élément n'est pas ajouté deux fois dans un groupe.

![Lien introuvable](img/missing-fr.png)

## Ajouter depuis n'importe où (menu Services)

1. Sélectionnez un volume, un dossier, une appli ou un fichier dans le Finder, ou le texte d'une adresse dans la barre d'un navigateur (un `https://` manquant est ajouté).
2. Clic droit, sous-menu **Services** tout en bas, puis **Ajouter à mLINKS**.
3. Avec plusieurs groupes, un panneau près du pointeur demande lequel. Échap ou un clic ailleurs annule.

![Choix du groupe et messages](img/chooser-fr.png)

Si **Ajouter à mLINKS** n'apparaît pas, ouvrez **Réglages Système › Clavier › Raccourcis clavier… › Services** et cochez-le dans **Fichiers et dossiers** et dans **Texte**. S'il manque encore, quittez puis relancez mLINKS.

## Raccourcis clavier

Sélectionnez un lien, cliquez sur le bouton sous **Raccourci clavier**, puis tapez la combinaison. Elle doit contenir ⌘, ⌥ ou ⌃, sauf pour une touche de fonction.

- Échap annule la saisie, ⌫ ou **Effacer** retire le raccourci.
- Si le raccourci sert déjà à un autre lien, mLINKS le nomme. S'il est pris par une autre appli, choisissez-en un autre.
- Les raccourcis fonctionnent partout, sans autorisation d'accessibilité, y compris pour un lien masqué du menu.

## Importer depuis QuickLinks

Sur une bibliothèque vide, choisissez **Importer depuis QuickLinks** ou **Depuis un export .CSV…**. Sinon, par le Terminal :

```bash
/Applications/mLINKS.app/Contents/MacOS/mLINKS --import export.csv
```

Les fichiers de QuickLinks sont seulement lus. Les groupes de même nom sont complétés, les doublons ignorés, et un raccourci déjà pris n'est pas repris.

## Réglages et mises à jour

En bas à gauche de la fenêtre :

- **Lancer à l'ouverture de session**.
- **Mises à jour automatiques** : mLINKS interroge GitHub une fois par jour, installe la nouvelle version quand vous n'êtes pas dans l'appli et se relance. La signature Developer ID et la notarisation sont vérifiées avant le remplacement.

**Rechercher les mises à jour…**, dans le menu, lance la recherche tout de suite.

## Données et aide

Les liens sont dans `~/Library/Application Support/mLINKS/links.json`. Copiez ce fichier pour les sauvegarder. S'il devient illisible, l'appli le met de côté sous le nom `links.illisible.json`.

L'interface existe en français, anglais, espagnol et italien, selon la langue du Mac (anglais sinon). Questions et bugs : [Issues GitHub](https://github.com/starbudweiser/mLINKS/issues). Licence MIT, © 2026 Starbudweiser.
