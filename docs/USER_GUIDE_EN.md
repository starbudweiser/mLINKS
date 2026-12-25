# mLINKS: user guide

mLINKS opens your apps, folders, files and web addresses from the macOS menu bar or with a keyboard shortcut. This guide matches version 1.1.7.

## Install

1. Download the [latest notarized release](https://github.com/starbudweiser/mLINKS/releases/latest).
2. Unzip it and move **mLINKS.app** to Applications. You need macOS 14 Sonoma or later.
3. Open the app. It shows no window and no Dock icon: a link icon appears in the menu bar.
4. Click that icon, then **Manage links…**. Opening the app again from the Finder shows the same window.

![Welcome screen](img/welcome-en.png)

## The menu

- Each group is a submenu, with the color you chose for its title. With only one group, its links show directly.
- A click opens the target. A file with no app to open it is shown in the Finder.
- Hold ⌥ to show an item in the Finder instead (not for web addresses).
- A greyed link has a target that cannot be found, for instance on an unplugged disk.
- Hidden links, and groups with no visible link, do not appear.
- At the bottom: updates, **Manage links…**, **About**, **Quit**.

## The manager window

![Manager window](img/manager-en.png)

Groups are on the left, their links in the middle, the selected link on the right.

### Groups

- **+** creates a group, a double-click renames it.
- The dot next to the title picks its color in the menu (eight colors or none).
- Reorder by dragging or with the arrows.
- A right-click renames or deletes. Deleting a group that holds links asks for confirmation and touches no file.

### Links

- **Add links…** takes several files, folders or apps at once.
- Drag and drop from the Finder onto the list or onto a group.
- **Web address…** expects a full address, including `https://`.
- To reorder, drag a row or use the arrows. Right-click, **Move to**, to change group.
- Details: name, target (**Choose another target…**), shortcut, **Show in the menu**, **Open**, **Show in Finder**.
- **Delete this link** acts immediately and leaves the file alone.
- The same item is not added twice to a group.

![Missing link](img/missing-en.png)

## Add from anywhere (Services menu)

1. Select a volume, folder, app or file in the Finder, or the text of an address in a browser's address bar (a missing `https://` is added).
2. Right-click, open the **Services** submenu at the bottom, then choose **Add to mLINKS**.
3. With several groups, a panel next to the pointer asks which one. Esc or a click elsewhere cancels.

![Group picker and messages](img/chooser-en.png)

If **Add to mLINKS** is missing, open **System Settings › Keyboard › Keyboard Shortcuts… › Services** and tick it under **Files and Folders** and under **Text**. If it is still missing, quit and reopen mLINKS.

## Keyboard shortcuts

Select a link, click the button under **Keyboard shortcut**, then type the combination. It needs ⌘, ⌥ or ⌃, unless you use a function key.

- Esc cancels recording, ⌫ or **Clear** removes the shortcut.
- If another link already uses the shortcut, mLINKS names it. If another app holds it, pick a different one.
- Shortcuts work everywhere with no Accessibility permission, including for links hidden from the menu.

## Import from QuickLinks

On an empty library, choose **Import from QuickLinks** or **From a .CSV export…**. Otherwise, use Terminal:

```bash
/Applications/mLINKS.app/Contents/MacOS/mLINKS --import export.csv
```

QuickLinks files are only read. Groups with the same name are completed, duplicates are skipped, and a shortcut already in use is not kept.

## Settings and updates

At the bottom left of the window:

- **Launch at login**.
- **Automatic updates**: mLINKS asks GitHub once a day, installs the new version while you are not using the app, then relaunches. The Developer ID signature and notarization are checked before anything is replaced.

**Check for updates…** in the menu checks right away.

## Data and help

Links are stored in `~/Library/Application Support/mLINKS/links.json`. Copy that file to back them up. If it becomes unreadable, the app sets it aside as `links.illisible.json`.

The interface comes in French, English, Spanish and Italian, following your Mac's language (English otherwise). Questions and bugs: [GitHub Issues](https://github.com/starbudweiser/mLINKS/issues). MIT license, © 2026 Starbudweiser.
