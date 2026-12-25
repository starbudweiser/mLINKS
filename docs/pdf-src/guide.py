"""mLINKS, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User guide"), "cover-guide.jpg")
d.cover(("Ranger ses liens en groupes, les ouvrir depuis la barre des menus ou au clavier, et en ajouter d'un clic droit.",
         "Sort your links into groups, open them from the menu bar or the keyboard, and add new ones with a right-click."))
d.toc(art="toc-guide.jpg")

# 1 -----------------------------------------------------------------------------------------------------------------------
S = ("Prise en main", "Getting started")
d.opener("1", S, ("Installer l'appli, la trouver dans la barre des menus et créer les premiers liens.",
                  "Install the app, find it in the menu bar and create your first links."), "start.jpg", ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Le premier lancement", "First launch")) +
      steps([("Téléchargez la dernière version notarisée sur <b>github.com/starbudweiser/mLINKS</b>, décompressez-la et placez <b>mLINKS.app</b> dans Applications. Il faut macOS 14 Sonoma ou plus récent.",
              "Download the latest notarized release from <b>github.com/starbudweiser/mLINKS</b>, unzip it and move <b>mLINKS.app</b> to Applications. You need macOS 14 Sonoma or later."),
             ("Lancez l'appli. Aucune fenêtre ne s'ouvre et le Dock reste vide : seule une icône de maillon apparaît dans la barre des menus.",
              "Open the app. No window appears and nothing shows in the Dock: you only get a link icon in the menu bar."),
             ("Cliquez sur ce maillon, puis sur <b>Gérer les liens…</b>. Ouvrir à nouveau l'appli depuis le Finder affiche la même fenêtre.",
              "Click that icon, then <b>Manage links…</b>. Opening the app again from the Finder shows the same window.")]) +
      shot("welcome", ("Tant qu'il n'y a aucun lien, la fenêtre propose l'import depuis QuickLinks ou depuis un export .CSV.",
                       "While there are no links yet, the window offers to import from QuickLinks or from a .CSV export."), width="92%"), S)

d.add(title(("Menu", "Menu"), ("Le menu de la barre des menus", "The menu bar menu")) +
      table((["Dans le menu", "Ce qui se passe"], ["In the menu", "What happens"]),
            [(["Un groupe", "Il s'ouvre en sous-menu, avec la couleur choisie pour son titre. S'il n'y a qu'un groupe, ses liens sont affichés directement."],
              ["A group", "It opens as a submenu, with the color you chose for its title. With only one group, its links show directly."]),
             (["Un lien", "La cible s'ouvre. Un fichier sans application associée est montré dans le Finder."],
              ["A link", "The target opens. A file with no app to open it is shown in the Finder."]),
             (["<kbd>⌥</kbd> maintenu", "Le lien devient « Afficher dans le Finder » (sauf pour une adresse web)."],
              ["Holding <kbd>⌥</kbd>", "The item turns into “Show in Finder” (except for web addresses)."]),
             (["Un lien grisé", "Sa cible est introuvable, par exemple parce que le disque est débranché."],
              ["A greyed link", "Its target cannot be found, for instance because the disk is unplugged."]),
             (["Gérer les liens…", "Ouvre la fenêtre de gestion."], ["Manage links…", "Opens the manager window."]),
             (["Rechercher les mises à jour…", "Interroge tout de suite GitHub. La ligne propose l'installation quand une version est prête."],
              ["Check for updates…", "Asks GitHub right away. The line offers to install when a new version is ready."]),
             (["À propos, Quitter", "Version installée, licence, et fermeture de l'appli."], ["About, Quit", "Installed version, license, and quitting the app."])]) +
      note(("Un lien masqué et un groupe sans lien visible n'apparaissent pas dans le menu. Un disque externe endormi ne bloque pas son ouverture.",
            "A hidden link, or a group with no visible link, does not appear in the menu. A sleeping external disk does not delay it.")), ("Menu", "Menu"))

# 2 -----------------------------------------------------------------------------------------------------------------------
S = ("La fenêtre de gestion", "The manager window")
d.opener("2", S, ("Les groupes à gauche, leurs liens au centre, la fiche du lien choisi à droite.",
                  "Groups on the left, their links in the middle, the selected link on the right."), "manage.jpg", ("Gestion", "Manager"), right=True)

d.add(title(("Gestion", "Manager"), ("Les zones de la fenêtre", "Parts of the window")) +
      shot_marked("manager", [(13, 22), ((33.5, 12), (35.5, 12)), (47, 45), ((67, 4), (72, 4)), (93, 16), (25, 93)],
                  [("Les groupes. <b>+</b> en crée un, un double-clic le renomme.", "Groups. <b>+</b> creates one, a double-click renames it."),
                   ("La pastille choisit la couleur du groupe dans le menu (huit teintes ou aucune).", "The dot picks the group's color in the menu (eight colors or none)."),
                   ("Les liens du groupe, avec leur cible et leur raccourci.", "The group's links, with their target and shortcut."),
                   ("<b>Adresse web…</b> et <b>Ajouter des liens…</b> alimentent le groupe affiché.", "<b>Web address…</b> and <b>Add links…</b> fill the current group."),
                   ("La fiche du lien sélectionné : nom, cible, raccourci, visibilité.", "The selected link: name, target, shortcut, visibility."),
                   ("Lancement à l'ouverture de session et mises à jour automatiques.", "Launch at login and automatic updates.")]), ("Gestion", "Manager"))

d.add(title(("Gestion", "Manager"), ("Ajouter et ranger", "Adding and sorting")) +
      bullets([("<b>Ajouter des liens…</b> accepte plusieurs fichiers, dossiers ou applis à la fois.", "<b>Add links…</b> takes several files, folders or apps at once."),
               ("Glissez des éléments du Finder sur la liste, ou sur un groupe à gauche.", "Drag items from the Finder onto the list, or onto a group on the left."),
               ("<b>Adresse web…</b> attend une adresse complète, avec <code>https://</code>.", "<b>Web address…</b> expects a full address, including <code>https://</code>."),
               ("Changez l'ordre en glissant une ligne ou avec les flèches. Le clic droit propose aussi <b>Déplacer vers</b> un autre groupe.", "Reorder by dragging a row or with the arrows. A right-click also offers <b>Move to</b> another group."),
               ("Supprimer un groupe qui contient des liens demande confirmation. Vos fichiers ne sont pas touchés.", "Deleting a group that holds links asks for confirmation. Your files are not touched."),
               ("<b>Supprimer ce lien</b> agit tout de suite.", "<b>Delete this link</b> acts immediately.")]) +
      shot("missing", ("Ici le disque « Archive » n'est pas branché : le lien est marqué « Introuvable ». Le dernier lien est masqué du menu.",
                       "Here the “Archive” disk is not connected, so the link reads “Not found”. The last link is hidden from the menu."), width="94%"), ("Gestion", "Manager"))

# 3 -----------------------------------------------------------------------------------------------------------------------
S = ("Ajouter depuis n'importe où", "Add from anywhere")
d.opener("3", S, ("Le menu Services de macOS envoie vers mLINKS ce que vous avez sélectionné dans le Finder ou dans un navigateur.",
                  "The macOS Services menu sends mLINKS whatever you selected in the Finder or in a browser."), "add.jpg", ("Services", "Services"))

d.add(title(("Services", "Services"), ("Ajouter à mLINKS", "Add to mLINKS")) +
      shot_side("chooser",
                "<p>1. Sélectionnez un volume, un dossier, une appli ou un fichier dans le Finder, ou le texte d'une adresse dans la barre d'un navigateur.</p>"
                "<p>2. Clic droit, puis <b>Services</b>, tout en bas du menu, puis <b>Ajouter à mLINKS</b>.</p>"
                "<p>3. S'il y a plusieurs groupes, un panneau près du pointeur demande lequel. <kbd>Échap</kbd> ou un clic ailleurs annule.</p>"
                "<p>Un message confirme l'ajout ou signale que le lien est déjà dans le groupe.</p>",
                "<p>1. Select a volume, folder, app or file in the Finder, or the text of an address in a browser's address bar.</p>"
                "<p>2. Right-click, then <b>Services</b> at the bottom of the menu, then <b>Add to mLINKS</b>.</p>"
                "<p>3. With several groups, a panel next to the pointer asks which one. <kbd>Esc</kbd> or a click elsewhere cancels.</p>"
                "<p>A message confirms the addition, or says the link is already in the group.</p>", width="50mm") +
      note(("<b>La ligne n'apparaît pas ?</b> Ouvrez <b>Réglages Système › Clavier › Raccourcis clavier… › Services</b> et cochez <b>Ajouter à mLINKS</b> dans <b>Fichiers et dossiers</b> et dans <b>Texte</b>. Si elle manque encore, quittez puis relancez mLINKS.",
            "<b>Menu item missing?</b> Open <b>System Settings › Keyboard › Keyboard Shortcuts… › Services</b> and tick <b>Add to mLINKS</b> under <b>Files and Folders</b> and under <b>Text</b>. If it is still missing, quit and reopen mLINKS.")), ("Services", "Services"))

# 4 -----------------------------------------------------------------------------------------------------------------------
S = ("Raccourcis clavier", "Keyboard shortcuts")
d.opener("4", S, ("Chaque lien peut avoir son raccourci global, utilisable dans n'importe quelle appli sans autorisation d'accessibilité.",
                  "Each link can have its own global shortcut, usable in any app with no Accessibility permission."), "keys.jpg", ("Clavier", "Keyboard"), right=True)

d.add(title(("Clavier", "Keyboard"), ("Définir un raccourci", "Setting a shortcut")) +
      steps([("Sélectionnez le lien dans la fenêtre de gestion.", "Select the link in the manager window."),
             ("Sous <b>Raccourci clavier</b>, cliquez sur le bouton.", "Under <b>Keyboard shortcut</b>, click the button."),
             ("Tapez la combinaison. Elle doit contenir <kbd>⌘</kbd>, <kbd>⌥</kbd> ou <kbd>⌃</kbd>, sauf pour une touche de fonction.",
              "Type the combination. It needs <kbd>⌘</kbd>, <kbd>⌥</kbd> or <kbd>⌃</kbd>, unless you use a function key.")]) +
      table((["Pendant la saisie", "Effet"], ["While recording", "Effect"]),
            [(["<kbd>Échap</kbd>", "Annule."], ["<kbd>Esc</kbd>", "Cancels."]),
             (["<kbd>⌫</kbd>", "Retire le raccourci, comme le bouton <b>Effacer</b>."], ["<kbd>⌫</kbd>", "Removes the shortcut, like the <b>Clear</b> button."]),
             (["Raccourci déjà attribué", "mLINKS nomme le lien qui l'utilise."], ["Shortcut already assigned", "mLINKS names the link that uses it."]),
             (["Pris par une autre appli", "Un message demande d'en choisir un autre."], ["Taken by another app", "A message asks you to pick another one."])]) +
      note(("Un lien masqué du menu garde son raccourci. Si la cible est introuvable au moment de l'ouvrir, une alerte le signale.",
            "A link hidden from the menu keeps its shortcut. If the target cannot be found when you open it, an alert says so.")), ("Clavier", "Keyboard"))

# 5 -----------------------------------------------------------------------------------------------------------------------
d.chapter("5", ("Import, mises à jour, données", "Import, updates, data"))
d.add(title(("Réglages", "Settings"), ("Import, mises à jour et données", "Import, updates and data")) +
      bi2("<h3>Reprendre ses liens QuickLinks</h3><p>Sur la bibliothèque vide, choisissez <b>Importer depuis QuickLinks</b> ou <b>Depuis un export .CSV…</b>. Une bibliothèque déjà remplie s'importe par le Terminal :</p><pre>/Applications/mLINKS.app/Contents/MacOS/mLINKS --import export.csv</pre><p>Les fichiers de QuickLinks sont seulement lus. Les groupes de même nom sont complétés, les doublons ignorés, et un raccourci déjà pris n'est pas repris.</p>",
          "<h3>Bringing in QuickLinks</h3><p>On an empty library, choose <b>Import from QuickLinks</b> or <b>From a .CSV export…</b>. Once you have links, import from Terminal:</p><pre>/Applications/mLINKS.app/Contents/MacOS/mLINKS --import export.csv</pre><p>QuickLinks files are only read. Groups with the same name are completed, duplicates are skipped, and a shortcut already in use is not kept.</p>") +
      bi2("<h3>Mises à jour</h3><p>Avec <b>Mises à jour automatiques</b> cochée, mLINKS interroge GitHub une fois par jour, installe la nouvelle version quand vous n'êtes pas dans l'appli et se relance. La signature Developer ID et la notarisation sont vérifiées avant le remplacement.</p><h3>Vos données</h3><p>Les liens sont dans <code>~/Library/Application Support/mLINKS/links.json</code>. Copiez ce fichier pour les sauvegarder. S'il devient illisible, l'appli le met de côté sous le nom <code>links.illisible.json</code>.</p>",
          "<h3>Updates</h3><p>With <b>Automatic updates</b> ticked, mLINKS asks GitHub once a day, installs the new version while you are not using the app, then relaunches. The Developer ID signature and notarization are checked before anything is replaced.</p><h3>Your data</h3><p>Links are stored in <code>~/Library/Application Support/mLINKS/links.json</code>. Copy that file to back them up. If it becomes unreadable, the app sets it aside as <code>links.illisible.json</code>.</p>"),
      ("Réglages", "Settings"))

# 6 -----------------------------------------------------------------------------------------------------------------------
d.chapter("6", ("Licence et soutien", "License and support"))
d.add(title(("Licence", "License"), ("Libre et gratuit", "Free and open source")) +
      identity("mLINKS fait partie du DESKTOP MAC TOOLKIT de Starbudweiser.", "mLINKS is part of Starbudweiser's DESKTOP MAC TOOLKIT.") +
      text("mLINKS est une recréation personnelle, repartie de zéro, de l'idée de QuickLinks d'Appyogi. Elle n'a aucun lien avec Appyogi et ne partage ni son code ni ses ressources.",
           "mLINKS is a personal, from-scratch take on the idea behind QuickLinks by Appyogi. It has no connection with Appyogi and shares none of its code or assets.") +
      text("Licence MIT, © 2026 Starbudweiser. Fourni en l'état, sans garantie. L'interface existe en français, anglais, espagnol et italien, selon la langue du Mac (anglais sinon).",
           "MIT license, © 2026 Starbudweiser. Provided as is, without warranty. The interface comes in French, English, Spanish and Italian, following your Mac's language (English otherwise).") +
      text("Questions et bugs : <b>github.com/starbudweiser/mLINKS/issues</b>. L'appli est gratuite ; vous pouvez soutenir le projet, sans contrepartie, sur <b>github.com/sponsors/starbudweiser</b>.",
           "Questions and bugs: <b>github.com/starbudweiser/mLINKS/issues</b>. The app is free; you can support the project, with nothing expected in return, at <b>github.com/sponsors/starbudweiser</b>.") +
      shot_side("about", "<p>La fenêtre <b>À propos</b>, ouverte depuis le menu, indique la version installée.</p>",
                "<p>The <b>About</b> window, opened from the menu, shows the installed version.</p>", width="40mm"), ("Licence", "License"))
