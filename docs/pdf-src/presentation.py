"""mLINKS, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Vos applis, dossiers, fichiers et adresses web à un clic, depuis la barre des menus du Mac.",
         "Your apps, folders, files and web addresses one click away, from the Mac menu bar."))
d.toc(art="toc-presentation.jpg")

S = ("Pourquoi mLINKS", "Why mLINKS")
d.opener("1", S, ("Les dossiers et les pages que l'on rouvre chaque jour sont dispersés entre le Finder, le Dock et les favoris du navigateur. mLINKS les réunit dans un seul menu.",
                  "The folders and pages you reopen every day are spread across the Finder, the Dock and browser bookmarks. mLINKS puts them in a single menu."),
         "start.jpg", ("Présentation", "Overview"))
d.add(title(("Présentation", "Overview"), ("Ce que fait mLINKS", "What mLINKS does")) +
      cards([("Un menu par groupes", "Chaque groupe devient un sous-menu, avec les icônes des éléments et la couleur que vous lui donnez.",
              "A menu in groups", "Each group becomes a submenu, with item icons and the color you give it."),
             ("Des liens vers tout", "Applis, dossiers, fichiers, volumes et adresses web. Une cible absente est signalée « Introuvable ».",
              "Links to anything", "Apps, folders, files, volumes and web addresses. A missing target is flagged “Not found”."),
             ("Des raccourcis globaux", "Un par lien, sans autorisation d'accessibilité.",
              "Global shortcuts", "One per link, with no Accessibility permission."),
             ("Ajout par le clic droit", "Le menu Services envoie une sélection du Finder ou une adresse de navigateur dans le groupe voulu.",
              "Right-click to add", "The Services menu sends a Finder selection or a browser address to the group you want.")]) +
      note(("Vous venez de QuickLinks ? Vos groupes et vos liens s'importent depuis sa base ou un export .CSV, sans les modifier.",
            "Coming from QuickLinks? Your groups and links import from its database or a .CSV export, which stay unchanged.")), ("Présentation", "Overview"))

S = ("Comment ça marche", "How it works")
d.opener("2", S, ("Une fenêtre pour ranger, un menu pour ouvrir.", "A window to organize, a menu to open."), "manage.jpg", ("Usage", "Use"), right=True)
d.add(title(("Atelier", "Workspace"), ("La fenêtre de gestion", "The manager window")) +
      shot("manager", ("Les groupes à gauche, les liens au centre, la fiche du lien choisi à droite. Les données montrées sont des exemples.",
                       "Groups on the left, links in the middle, the selected link on the right. The data shown is sample data.")), ("Usage", "Use"))
d.add(title(("Usage", "Use"), ("En quatre gestes", "In four moves")) +
      steps([("<b>Ajouter.</b> Glissez depuis le Finder, ou passez par Services › Ajouter à mLINKS.", "<b>Add.</b> Drag from the Finder, or use Services › Add to mLINKS."),
             ("<b>Ranger.</b> Créez des groupes, changez l'ordre, choisissez une couleur.", "<b>Sort.</b> Create groups, change the order, pick a color."),
             ("<b>Ouvrir.</b> Passez par le menu, ou tapez le raccourci du lien.", "<b>Open.</b> Go through the menu, or type the link's shortcut."),
             ("<b>Retrouver.</b> Maintenez <kbd>⌥</kbd> dans le menu pour montrer l'élément dans le Finder.", "<b>Locate.</b> Hold <kbd>⌥</kbd> in the menu to show the item in the Finder.")]) +
      shot_side("chooser", "<p>Le panneau de choix du groupe et les deux messages de confirmation.</p><p>Si « Ajouter à mLINKS » manque dans le menu Services, cochez-le dans Réglages Système › Clavier › Raccourcis clavier… › Services.</p>",
                "<p>The group picker and the two confirmation messages.</p><p>If “Add to mLINKS” is missing from the Services menu, tick it in System Settings › Keyboard › Keyboard Shortcuts… › Services.</p>", width="46mm"), ("Usage", "Use"))

S = ("En bref", "At a glance")
d.opener("3", S, ("La fiche technique.", "The facts."), "keys.jpg", S)
d.add(title(S, ("Fiche technique", "Facts")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.1.7"], ["Version", "1.1.7"]),
             (["Système", "macOS 14 Sonoma ou plus récent"], ["System", "macOS 14 Sonoma or later"]),
             (["Présence", "Barre des menus seule, sans icône dans le Dock ; lancement à l'ouverture de session en option"], ["Presence", "Menu bar only, no Dock icon; optional launch at login"]),
             (["Langues", "Français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Données", "Un fichier local, <code>links.json</code>"], ["Data", "One local file, <code>links.json</code>"]),
             (["Distribution", "Version notarisée sur GitHub, mises à jour automatiques désactivables"], ["Distribution", "Notarized release on GitHub, automatic updates that you can turn off"]),
             (["Licence", "MIT, © 2026 Starbudweiser, sans garantie"], ["License", "MIT, © 2026 Starbudweiser, no warranty"])]) +
      identity("mLINKS · DESKTOP MAC TOOLKIT<br><span style='font-size:10pt'>github.com/starbudweiser/mLINKS</span>",
               "mLINKS · DESKTOP MAC TOOLKIT<br><span style='font-size:10pt'>github.com/starbudweiser/mLINKS</span>"), S)
