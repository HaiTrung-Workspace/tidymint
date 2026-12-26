# Changelog

All notable changes to Tidymint. Dates are release dates.

## 1.0.8 (2026-12-26)

- Fix: macOS 27.3: Mintangle and Mintbar show the new steps to grant their permission in System Settings, where macOS no longer asks by itself
- macOS 27.3: when macOS lets Tidymint control only the apps you chose, Mintangle and Mintbar say so and show how to allow every app
- Fix: Mintdrop: Undo on the shelf takes the newest step that can still be undone; a step that cannot be undone no longer hides the ones before it

## 1.0.7 (2026-12-23)

- Fix: Mintclip: a copy made in an app on your Ignored apps list is no longer kept when you switch apps right after it, and the first copy after using such an app is kept again
- Fix: Mintbar: Siri picked from a group on a second display is clicked on that display, instead of waiting a few seconds and clicking the one on the main display
- Fix: Mintdrop: Undo answered with Cancel keeps the step so you can undo later, and undoing a compressed file moves nothing when another file has taken the original's place
- With nobody at the Mac, Tidymint wakes it far less often

## 1.0.6 (2026-12-19)

- Clean by App finds Slack downloaded from slack.com, not only the App Store version
- System Data says when macOS keeps the iPhone and iPad backups folder from Tidymint, with a button to the setting, instead of showing no backups
- Fix: Mintdrop: Undo and Quick actions on the shelf switch language with the app

## 1.0.5 (2026-12-17)

- New: try every Plus feature for 14 days from the first time you open Tidymint. No card, nothing renews
- A reminder two days before the trial ends, so nothing locks by surprise
- Fix: Mintbar: Siri in a group opens its search bar again on macOS 27.3, and no longer takes Time Machine's icon

## 1.0.4 (2026-12-14)

- The usage data question is shorter and says what it's for. The switch in Settings is now called Share usage data. Your earlier answer stays as it was

## 1.0.3 (2026-12-14)

- Usage numbers are sent only if you say yes. Tidymint asks once, and you can change it in Settings. Details in Privacy
- Fix: Mintclip uses much less memory with many copied pictures, and the arrow keys keep the selected item in view
- Fix: Clean Now also leaves out folders locked by their own permissions, and the message for an item that can't be moved no longer points only to Full Disk Access

## 1.0.2 (2026-12-11)

- Fix: without Full Disk Access, the Trash page says "Not read" instead of showing an empty Trash
- Fix: Clean Now no longer lists folders macOS won't let Tidymint move, so a clean no longer ends with items refused

## 1.0.1 (2026-12-05)

- New: from this version, Tidymint updates in one click. It checks the download's signature and Apple notarization before replacing the app. By default the update installs when you quit; you can turn this off in Settings
- New: What grew, on the Statistics page, lists the folders that grew by 100 MB or more over 1, 7 or 30 days. Measured once a day, and the record stays on your Mac. On a laptop running on battery, it waits for the charger
- New: Clean by App lists Claude. Scratch folders of old Claude Code sessions are shown for you to review, never ticked. Conversation history and the Cowork virtual machine stay locked
- New: System Data shows apps' temporary files and suggests a restart when the Mac has been on for a week with 10 GB or more of them. Tidymint never restarts the Mac
- New: Clean Now offers the compiler module cache (clang, Swift)
- New: a card introduces Mintangle, Mintbar, Mintdrop and Mintclip once, each with its own switch
- Fix: System Data shows swap again
- Fix: a Mintbar group shows the current state of an icon, such as a VPN or Wi-Fi icon, instead of an old picture
- Fix: Siri in a Mintbar group opens its small chat panel instead of full-screen voice mode
- Fix: Undo on Duplicates and Clean Now puts the list back as it was, with only the files that really came back. After Empty Trash, the old "Put back" line goes away, and an app removed outside Tidymint leaves the Uninstall list
- Fix: with Hold keys and drag on, removing Tidymint from Accessibility and adding it back while it runs no longer stops the mouse on the whole Mac. The option comes back by itself once macOS allows it again

## 1.0.0 (2026-11-22)

- New: Tidymint is now notarized by Apple, with no "Open Anyway" step
- New: Tidymint Plus. Try it for 14 days, then buy one tool or the bundle of all five
- New, off by default: Mintclip keeps what you copy to paste again, 100 items for free. Text over 10,000 characters is cut short
- New: Mintsort, part of Plus, sorts a folder into groups. You see the plan before it is applied
- New, off by default: the Plus bundle can empty the Trash by age or size. Those items are deleted for good and Undo can't bring them back
- The update check now carries usage statistics and a random number for this copy. The automatic check switch is gone, so this can't be turned off. Details in Privacy
- Fix: no more iCloud Drive permission prompt when you first open the app. The Trash count no longer includes the iCloud Drive Trash

## 0.6.0 (2026-11-15)

- New: Mintbar gathers menu bar icons behind one group icon you choose. Click the group to fan its apps out, click an app to open its menu. Up to 2 groups of 4 apps. Off by default; on macOS 27, macOS asks for Accessibility and Screen Recording only when you turn it on
- New look: the app icon is a mint leaf, the sidebar is a glass pane on macOS 26 and later, and Clean Now cards are lighter
- New: switch pages with ⌘1 to ⌘7; the keys are shown in the sidebar
- Mintangle keeps halves, corners, Maximize, Center, Restore and dragging to an edge. Mintdrop holds up to 5 items, dragged out one at a time
- The code of the Mint tools is no longer in the public repository. The cleaning core stays open
- Fix: Undo keeps its record for items that could not be put back (for example when you cancel the password prompt), so you can try again

## 0.5.2 (2026-11-10)

- New: Clean by App lists local AI models (Ollama, Hugging Face, LM Studio), one row per model. Files shared between models are shown apart and go only when every model using them is selected. Keys and sign-in tokens stay locked
- New: Clean Now finds libraries of projects left alone for 6 months (node_modules, Python environments, build folders) and Git working copies that Git or an AI coding tool left behind. Never ticked for you, and checked again the moment you clean
- New, off by default: when you drag an app to the Trash, Tidymint lists what the app left in Library. Nothing is ticked or removed for you. Turn it on in Settings
- Fix: the Uninstaller no longer ticks folders that belong to another installed app with a similar identifier
- Fix: Undo puts everything back when a folder and something inside it were cleaned together, and also restores broken shortcuts (symlinks). The Trash page counts hidden folders
- Fix: in Duplicates, Select all extra copies says why when no copy can be picked, and two extra copies that share their data are picked together. Empty Trash names the app holding files open. Check for Updates confirms when you are on the latest version

## 0.5.1 (2026-11-06)

- Fix: in Duplicates, Select all extra copies switches to Deselect all again when a group holds copies Tidymint never picks on its own (APFS clones, files in project folders)
- Fix: an empty Trash no longer shows a few KB left over from a hidden Finder file on an external drive

## 0.5.0 (2026-11-06)

- New: Mintangle arranges windows with keyboard shortcuts (halves, quarters, thirds, two thirds, maximize, center, next screen) or by dragging a window to an edge or corner. Shortcuts can be changed. Off by default; macOS asks for Accessibility permission only when you turn it on
- New: Mintdrop, a drop shelf. Shake the pointer while dragging files, or press ⌃⌥S, to collect files from several places, then drag them out together, move them to a folder, or put them in the Trash with Undo. Off by default, nothing is copied
- Show instead of hide: Clean Now lists every folder that holds something, with items under 500 KB folded into one row you can select instead of being left out. The Uninstaller shows Apple and protected apps (locked). Large Files includes hidden files (tagged)
- Every rule that stays has a one-line note on its page (Clean by App, Large Files, Duplicates, Leftovers, Installers, Startup)
- Duplicates recognises copies that macOS made without using extra space (APFS clones). Removing one frees nothing, so Tidymint never picks it for removal
- The Uninstaller also removes the extension folders of the app being removed. Extensions of apps that are still installed are no longer called leftovers
- Safer: Space Lens no longer lets you move the home folder's own Library, Desktop, Documents or Trash folders to the Trash, and Empty Trash no longer freezes the window on a large Trash
- Fixed: moving files from Desktop and Documents synced with iCloud to the Trash could fail with error 513. The Trash page also counts the iCloud Drive Trash
- Fixed: the app could quit after cleaning, or after uninstalling the last app in the list

## 0.4.0 (2026-11-05)

- New look: Settings and the rest of the app follow the macOS style, with sections that fold, standard text and control sizes, and warnings lined up in their own column. The window keeps its proportions when you change the text size
- New: open files from the lists. Click or press Space for Quick Look, double-click to open in its app, right-click for Open With, Show in Finder and Copy Path
- New: the Uninstaller has a search box, remembers how you sorted it, and also finds the app's own cache and temp folders in /private/var/folders
- New: switches in Settings to hide the menu bar icon and to turn off the daily check for a new version (Check Now still works). Add files or folders to the Ignore List yourself
- New: Space Lens can also map an external drive that is plugged in
- Fixed: the Trash page could count a folder on an external drive that Finder does not treat as Trash, so the number stayed the same after emptying. It now shows what is left on each drive

## 0.3.8 (2026-11-04)

- New: Duplicates and Large & Old Files can also scan external drives and extra folders you add in Settings. When the same file is on your Mac and on a drive, you choose which copy to keep
- New: a one-line question on Clean Now after two weeks of use, "Is Tidymint helping you?". One click, no email, asked at most twice
- New look for the Scan button: the mint leaf, with the word showing when you hover
- Fixed: Ignore in the Uninstaller and in Duplicates did not take effect, so an ignored file could still go to the Trash
- Fixed: the Trash page counts drives too, Undo goes away once you empty the Trash, Uninstall waits until related files are listed, and the month viewer frees space right after the Trash is emptied
- The daily update check now goes through update.tidymint.app and is counted by app and macOS version only; nothing else about your Mac is sent (see Privacy)

## 0.3.7 (2026-11-03)

- New: Clean by App opens each month as a grid of photos and videos, split by week. Tick single files, a whole week or the whole month, drag a box over many, or Shift-click a range
- Photos and videos saved without a file extension (Zalo, Telegram, WhatsApp) now show real thumbnails and open large
- App index files (Zalo, Telegram) are kept out of the photo grid and the month counts; Telegram stickers and unfinished downloads are labelled
- Uses much less memory: less at launch, no more spikes when Duplicates reads large files, and memory goes back to macOS when the window closes
- Safer: Clean by App never offers Telegram's own database files, which have no file extension and could be listed with the media before
- The Trash page names the app of the last Clean by App session

## 0.3.6 (2026-10-30)

- New: "What is in System Data" in Space Lens shows iPhone backups, iOS update files and Xcode leftovers you can clean, leftover browser copies, and where to handle the rest
- New: Statistics shows a chart of free space per day (7, 30 or 90 days)
- Clean Now lists Xcode build data per project, never pre-selected
- Clean by App: CapCut rendering cache and proxies, now checked on a real Mac
- Space Lens explains more folders: CapCut, Docker, Homebrew, Xcode archives
- New app icon; Advanced in the sidebar starts folded
- New menu bar icon: a mint leaf that fills as your disk fills, turns amber when free space gets close to your warning level and red below it
- Safer Uninstaller: Undo puts the app back too, not only its files; browser web apps are marked and explained
- Safer cleaning: a file the Trash refuses on an external or network drive is reported, never moved
- Uninstaller now removes apps installed for every user, such as App Store apps: Finder moves them to the Trash and macOS asks for your password, which Tidymint never sees; error messages say what to do next
- Xcode archives are never offered for removal; simulator caches and CapCut caption and voice-over files are no longer pre-selected
- New Contact page, and tooltips on small buttons

## 0.3.5 (2026-10-28)

- Clean Now shows results as cards, and the scan shows which step it is on
- Done screen after a clean: space recovered, with Undo and Open Trash
- Every page shows how many items are selected and their total size
- Photo and video thumbnails in Large Files, Duplicates and Space Lens
- Space Lens: select items and move them to the Trash, with back and forward
- Uninstaller: filter and sort the app list
- Clean by App now covers Telegram, WhatsApp, Slack, VS Code and Outlook
- Settings shows whether Full Disk Access is on, with a button to turn it on
- Sidebar: clearer icons, a number only on Settings, labels never cut off at any text size
- Support the project in the menu bar menu
- Sizes use one decimal, with a decimal comma in Vietnamese

## 0.3.4 (2026-10-27)

- New: text size (Small, Default, Large) in Settings
- Sidebar shows a spinner while a page scans and a dot when a result is waiting
- Trash in the sidebar shows when it has something in it
- Support the project button in Settings
- Low disk space alert takes any number of GB; 0 turns it off
- Space Lens moved to the top of Advanced; Cleanup details now opens from Clean Now

## 0.3.3 (2026-10-27)

- Reminder on the home page when Full Disk Access is off, with a button to the right setting
- Fewer permission pop-ups when Full Disk Access is off
- Duplicate finder says when the link check is running
- Only one copy of Tidymint runs at a time: launching a new build quits the old one
- Install guide with a screenshot for every step

## 0.3.2 (2026-10-27)

- New: Star White, a light theme
- New app icon and favicon
- Better readability on every theme
- Vietnamese: remaining text translated, dates in Vietnamese

## 0.3.1 (2026-10-27)

- New: Clean by App for Zalo, Chrome, Edge, Cốc Cốc and CapCut
- New: Undo the last clean from the Trash page
- Safety level on every cleanup group
- Uninstaller and Startup Items are more careful about what they pre-select and flag
- Update check in Settings
- Darker mint theme

## 0.3.0 (2026-10-26)

- Universal build for Apple silicon and Intel, macOS 14 or later
- Download and install guide in English and Vietnamese
- Contact address hello@tidymint.app in the app, website and privacy policy

## 0.2.0 (2026-10-26)

- Renamed from Disk Cleanup to Tidymint, mint theme and mint-leaf icon
- New screenshots and the tidymint.app website

## 0.1.0 (2026-10-25)

- First public build: Smart Scan, Cleanup, Uninstaller, Large and old files, Duplicates, Space Lens, Cloud Cleanup, Startup Items, Statistics
- Everything always goes to the Trash, nothing is deleted outright
- English and Vietnamese
