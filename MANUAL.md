# Session Deck Beta 5

![Session Deck • Home, plug-in discovery, FM-1 setup and Sample Lab • Black Eclipse Software LLC](https://prestodaproducer-commits.github.io/assets/branding/session-deck-studio.jpg)

Installation, user and developer manual · 1.1.0-beta.5 · 31 December 2026

Black Eclipse Software LLC · Steam Deck LCD / Windows 11 x64

- [A · Choose your starting point](https://prestodaproducer-commits.github.io/manual.html#start)
- [B · Make a backup you can open](https://prestodaproducer-commits.github.io/manual.html#backup)
- [C · Make Windows installation media](https://prestodaproducer-commits.github.io/manual.html#media)
- [D · Install Windows only if needed](https://prestodaproducer-commits.github.io/manual.html#windows)
- [E · Get the correct drivers](https://prestodaproducer-commits.github.io/manual.html#drivers)
- [F · Install Session Deck Beta 5](https://prestodaproducer-commits.github.io/manual.html#install)
- [G · Add your own music tools](https://prestodaproducer-commits.github.io/manual.html#tools)
- [H · Home and applications](https://prestodaproducer-commits.github.io/manual.html#home)
- [I · Sample Lab](https://prestodaproducer-commits.github.io/manual.html#lab)
- [J · Repair, removal and project recovery](https://prestodaproducer-commits.github.io/manual.html#repair)
- [K · Return to SteamOS](https://prestodaproducer-commits.github.io/manual.html#steamos)
- [L · Qualification and known limits](https://prestodaproducer-commits.github.io/manual.html#limits)
- [M · Troubleshoot and get help](https://prestodaproducer-commits.github.io/manual.html#help)
- [N · Licensing transition and notices](https://prestodaproducer-commits.github.io/manual.html#notices)
- [O · Build the community edition](https://prestodaproducer-commits.github.io/manual.html#development)
- [P · Modify the interface and Sample Lab](https://prestodaproducer-commits.github.io/manual.html#modding)

## A · Choose your starting point

> **IMPORTANT — READ BEFORE INSTALLING**
>
> Session Deck requires a separately installed copy of Windows.
>
> Replacing SteamOS with Windows through a clean installation can erase your Steam Deck's existing operating system, installed games, settings, local game saves and personal files.
>
> Back up all important data before continuing.
>
> Windows, SteamOS, drivers, firmware, DAWs, plugins and other third-party software are not included with Session Deck.
>
> Session Deck itself does not format drives or install operating systems.
>
> You can restore SteamOS using Valve's official recovery tools, but restoring SteamOS may also erase your Windows installation and associated data.
>
> Verify backups. Formatting or deleting partitions can destroy unrelated files, recovery partitions, downloads and desktop configuration. Disconnect extra storage before disk selection.

Session Deck is a Windows interface for organizing production tools on Steam Deck. Sample Lab opens inside the same application. Use your own licensed tools and audio. Eligible software is available under [MIT](https://prestodaproducer-commits.github.io/license.html), including integrated Lab. Official branding remains reserved. The official ZIP is unsigned. Community builds are independently maintained. Physical controls, docks, scaling and sustained audio remain incompletely qualified. Budget separately for Windows, storage, accessories and other software.

- **Working Windows 11 x64 already?** Keep it. Confirm drivers in E, then go straight to F. Installing this app requires no disk erasure.
- **Still running SteamOS?** Read A through E and K before changing anything. Keeping SteamOS and skipping installation is safe if eligibility, backups or recovery are uncertain.
- **Already installed?** Start at H for navigation, I for your first kit or J for repair. Read the limits in L before relying on a session.

Session Deck is a free, open-source, unified music production interface designed for Steam Deck running Windows 11.

**All-in-one production for on the go — DAWs, Standalone, VSTs, FM-1, and more!**

Use the touchscreen-friendly launcher to open your independently installed DAW and standalone instruments. Your DAW handles its own sessions and compatible plug-ins. Install Center links to software publishers. FM-1 needs an external runtime and authorized firmware. Sample Lab is built in. Use Workspace to arrange windows and Desktop Mode to switch to Windows.

**[Join the Session Deck Facebook group](https://www.facebook.com/groups/1400693771946377)** to share music, setups and tutorials, ask questions or suggest a workflow. Use [GitHub Discussions](https://github.com/prestodaproducer-commits/session-deck/discussions) for technical help, modding and development.

> Beta 5 is available. Keep Betas 1–4 closed. Never restore quarantined files or weaken Windows protections.

### Check eligibility first

Beta 5 targets Steam Deck LCD, Windows 11 x64, 16 GB RAM and 1280 × 800. OLED and other PCs lack equivalent qualification. Native SteamOS, ARM and 32-bit Windows fall outside scope. Check the original order or case model against [Valve hardware listings](https://help.steampowered.com/en/faqs/view/3D15-B320-C20E-BACD). Confirm LCD or OLED before choosing any drivers. Drive capacity alone is ambiguous.

Check [Microsoft's current requirements](https://support.microsoft.com/en-us/windows/experience/compatibility/windows-11-system-requirements). These include a supported 64-bit processor with at least two cores at 1 GHz, 4 GB RAM, 64 GB storage, UEFI with Secure Boot capability, TPM 2.0, DirectX 12 graphics with WDDM 2.0 and a 720p display above nine inches with eight bits per channel. **The built-in Deck display is smaller.** A working reference setup does not establish Windows eligibility or support. Proceed only with a qualifying configuration. Stop if requirements fail or remain uncertain. Never bypass setup checks.

### Equipment checklist

- Use a charged Deck on reliable power, a USB-C adapter or powered hub with charging passthrough, wired keyboard and mouse, and working internet. Arrange compatible networking in advance, such as supported USB Ethernet. Personal setup can require a Microsoft account.
- Have a second working Windows PC with admin access, a separate backup drive, two clearly labeled blank USB drives of at least 8 GB each and enough space for extracted drivers. Larger media may be needed. Reserve one USB for Windows and one for Valve recovery. Keep backups separate from both.
- Read [Valve's driver notes](https://help.steampowered.com/en/faqs/view/6121-ECCD-D643-BAA8) before leaving SteamOS, especially the OLED Bluetooth BIOS prerequisite. Direct firmware questions to Valve. No firmware work takes place in this guide.

### App requirements
Use Windows 11 x64 with .NET Framework 4.8 or compatible 4.8.x, Windows SQLite, Windows desktop components and working drivers. Use a standard account with writable local AppData, Start menu and Desktop folders and Windows shortcut support. Allow **10 MB** for installation and temporary space, plus space for the download, extracted files, index, backups, projects, recordings, renders and external tools. This is a planning allowance. Audio can use much more.



## B · Make a backup you can open

1. Close games and apps. List each Steam account, game, non-Steam program, project, save slot and storage location. Record internal drive model and capacity from system storage information. Photograph the layout privately if helpful.
2. Connect to the internet. For each game, check [Steam Cloud support](https://help.steampowered.com/en/faqs/view/68D2-35AB-09A9-7678), its sync preference and whether sync finished after closing the game. Resolve conflicts before continuing. A Cloud badge alone cannot guarantee all saves or files survived.
3. In SteamOS use Steam → Power → Switch to Desktop. In the file manager inspect Home, Desktop, Documents, Downloads, Music, Pictures and project folders. Show hidden files with Ctrl+H. Check .config, .local/share, Steam userdata and the game's steamapps/compatdata folder for local saves. Locations vary by title and library. Consult each developer's save instructions and copy the complete relevant folder. Record the original paths.
4. Include custom mappings, presets, artwork, DAW projects and linked audio. Review microSD separately. Secure account recovery information and encryption keys privately. Never attach them to a report.
5. Choose an external drive with enough free space and a filesystem readable by the intended restore system. If asked to initialize or format an existing drive, cancel. Copy into a dated folder, preserving directory names. Leave originals in place.
6. Eject, reconnect and open several files directly from the backup on another compatible machine. Compare counts and sizes. Check critical copies with a hash tool. Restore one save to a spare folder and check it against the original. Keep a second copy of irreplaceable work.
7. Prepare the Valve recovery USB in K through the media creation step only. Confirm you can identify both USBs. Eject and put away recovery media, backups and microSD before setup.

> **Stop if a save is missing, the backup is unreadable or the target disk is uncertain.** Reimaging cannot recover erased files.

## C · Make Windows installation media

1. On the other PC, confirm your right to use Windows on this device, the exact edition and how to activate it. Use a valid product key or applicable digital license. Check [Microsoft activation guidance](https://support.microsoft.com/en-gb/windows/activation/activate-windows?nochrome=true). A license on a different PC may not transfer.
2. Type or follow [Download Windows 11](https://www.microsoft.com/en-us/software-download/windows11). Check HTTPS and the exact www.microsoft.com domain. Use the **Create Windows 11 Installation Media** section for x64. Save the Media Creation Tool. Check the Microsoft signature in file Properties before running. Avoid repacks.
3. Copy any USB contents you need elsewhere and verify the copies. Disconnect other removable storage. Insert the blank Windows USB and check its label, drive letter and capacity in File Explorer. Run the tool as administrator on that PC. Review the terms and select installation media for another PC where offered. Confirm language and x64 edition.
4. Choose USB flash drive. **The tool erases this device.** Match its letter and capacity to your notes before proceeding. If unclear, cancel and compare the list with the stick removed. Never select the backup disk.
5. Wait for completion, use Finish and safely eject. Label it Windows x64. An alternative for archiving is the x64 ISO from the same Microsoft page. Select language, use its verification section to compare SHA-256 for that exact image and keep it separately. Copying an ISO file to a blank stick alone does not make this installer.

### Plan the connections

```text
AC power  -->  USB-C hub  -->  Deck
                  |-- keyboard and mouse
                  |-- Windows setup USB
                  +-- network if required

Disconnected: backup, microSD, recovery USB
```

The diagrams in C and D are connection and menu guides. Actual firmware and Setup labels vary. Deck views are cropped from a device running Beta 1. Setup, discovery, migration, workspace and the current launch controls show Beta 4 on Windows. The Sample Lab examples use Beta 1 test data except for the Beta 4 Projects screen. No screenshot certifies hardware or third-party compatibility.

## D · Install Windows only if needed

> **Already running compatible Windows? Skip this chapter.** This is a clean replacement, with no dual-boot or data-preservation promise. Check A before continuing.

### Start from the Windows stick

1. Download the correct drivers in E to separate media first. Shut down fully. Connect power and the devices in C. Keep the driver storage disconnected during disk selection.
2. Follow [Valve's Deck boot menu procedure](https://help.steampowered.com/en/faqs/view/65B4-2AA3-5F37-4227) with the Windows USB connected. Hold Volume Up, tap Power and release Volume Up at the chime. Use the directional pad and A to open Boot Manager. Choose the EFI USB entry matching your Windows stick. If absent, shut down, check media and hub, then retry. Stop if firmware rejects the media.

```text
[ Volume + ] hold    [ Power ] tap
          | chime / release +
          v
     Boot Manager  -->  EFI USB Device
          |
          +-- Unknown device? Stop and check.
```

3. In Windows Setup confirm language, region and keyboard. Choose the Windows 11 installation path. Recovery options are for troubleshooting. Follow [Microsoft's clean install screens](https://support.microsoft.com/en-gb/windows/deployment/install-upgrade/reinstall-windows-with-the-installation-media?nochrome=true). Proceed past the deletion acknowledgement only for an intended full wipe. Enter your valid key when prompted or use the applicable digital-license option. Match the licensed edition. Review the terms. Older builds may label the clean route Custom.

### Identify the disk twice

```text
Disk list (conceptual, never assume a number)
  Internal model + full capacity match?
    YES --> confirm backup and disk identity
    NO  --> cancel
  Installer / removable / unknown --> leave alone
```

> **Danger · Deleting or formatting partitions permanently destroys data.** This can remove SteamOS, recovery partitions and every local save. The wrong disk could erase unrelated files. Cancel unless your backup has been opened and verified, extra storage is disconnected and the target is unmistakable.

4. Match the internal disk to the model, total size and layout recorded in B. Individual partitions are smaller than the disk. Never choose by number alone. Microsoft illustrates Disk 0. If your layout differs or there is any ambiguity, stop and seek qualified help.
5. Only for the confirmed full replacement described by Microsoft, select each partition on that verified internal disk and choose Delete, confirming each one individually. Leave other disks untouched. Formatting alone empties a volume and does not perform this layout change. Select the resulting unallocated space on the target and choose Next. Check the final summary before Install.
6. Keep power connected through restarts. Let it boot the internal Windows installation. If the USB prompt returns, avoid starting Setup again. After the initial file copy and restart choose Windows Boot Manager when needed.
7. Follow the regional, keyboard, network, account, privacy and sign-in prompts. Use a supported network adapter if Wi-Fi is unavailable. Save any recovery key securely. Check Settings → System → Activation. Install the drivers in E. Use Settings → Windows Update → Check for updates, restart as requested and check again. If eligibility or activation fails, contact Microsoft.

## E · Get the correct drivers

Open [Valve Windows Resources](https://help.steampowered.com/en/faqs/view/6121-ECCD-D643-BAA8) on a connected computer. Valve supplies these files as-is with no Windows support commitment. Choose the exact model identified in A, download each applicable archive and extract each into a separate labeled folder. Transfer them after disk setup. Check the current Valve instructions first if filenames change.

### Steam Deck LCD

Run setup.exe in the APU folder before audio. For Wi-Fi use install.bat, for Bluetooth use installdriver.cmd and for the SD reader run its own setup.exe. For audio, install both cs35l41.inf and NAU88L21.inf. Right-click each Setup Information file, expand Show more options if necessary and select Install.

### Steam Deck OLED

Use only the OLED section. Check Valve's BIOS prerequisite for Bluetooth before switching systems. Use its APU and card-reader setup programs. The Wi-Fi and Bluetooth entries currently use qcwlan64.inf and qcbtuart.inf. Audio adds amdi2scodec.inf to the two names above. Use the OLED downloads for all three. Check the current Bluetooth microphone limitation.

### Verify before adding music software

Honor restart prompts and save work between installations. Apart from prerequisites such as APU before LCD audio, follow current vendor guidance for order. Boot into Windows and test a trusted web page, confirm display resolution and graphics adapter in Windows Settings, play a low-volume test sound and inspect Device Manager for warnings. Try the reader with spare media. If a device is absent, recheck model and extraction, restart and consult Valve's notes. Avoid third-party driver packs. Stop here if essential devices still fail.

## F · Install Session Deck Beta 5

Microsoft Defender detected the Beta 4 launcher. The reason remains unknown. Beta 5 passed 95 checks and protected Windows 11 installation, recovery and reboot tests. Defender recorded no threats in the test. SmartScreen showed an unknown publisher. Both executables are unsigned. Checksums cannot authenticate a publisher. [Security review](https://github.com/prestodaproducer-commits/session-deck/blob/v1.1.0-beta.5/SECURITY.md) · [Build manifest](https://github.com/prestodaproducer-commits/session-deck/releases/download/v1.1.0-beta.5/build-manifest.json)

Open the [official website](https://prestodaproducer-commits.github.io/) and choose Get started. Check the prerequisites and backup warnings in A. This step assumes working Windows. The free download needs no account. Choose the named release asset. GitHub's automatic source archives contain the community source.

### Verify your copy

Use only the official Session Deck Beta 5 release page published by Black Eclipse Software LLC at [GitHub Releases](https://github.com/prestodaproducer-commits/session-deck/releases/tag/v1.1.0-beta.5).

Download [Session-Deck-Beta-5.zip](https://github.com/prestodaproducer-commits/session-deck/releases/download/v1.1.0-beta.5/Session-Deck-Beta-5.zip) and [SHA256SUMS.txt](https://github.com/prestodaproducer-commits/session-deck/releases/download/v1.1.0-beta.5/SHA256SUMS.txt). Avoid reposted installers and third-party mirrors. Open PowerShell in the download folder. Run the following command and compare all 64 characters with the ZIP line from that trusted source. A checksum detects differences. A checksum supplied only by an unknown sender cannot establish publisher identity.

    Get-FileHash -Algorithm SHA256 -LiteralPath '.\Session-Deck-Beta-5.zip'

If the values differ, stop. Right-click a matching ZIP and choose **Extract All** into a new local folder. Open PowerShell in the extracted **Session-Deck-Beta-5** folder. Run the command below and compare all 64 characters with the **Installer/Session-Deck-Beta-5-Setup.exe** line in the official SHA256SUMS.txt.

    Get-FileHash -Algorithm SHA256 -LiteralPath '.\Installer\Session-Deck-Beta-5-Setup.exe'

> The installer is unsigned. Windows may show a SmartScreen warning or an unknown publisher. **Do not run setup** if either hash differs, security software reports a threat, Windows blocks the file or you cannot verify its origin. Keep Microsoft Defender, SmartScreen and other protections enabled. Setup needs no administrator approval.

### Updating from an earlier beta

Save your work, back up Data and quit all editions. Beta 5 has its own folder and Start entry. On first launch choose a trusted data backup to import, or skip to start fresh. Import replaces the active Beta 5 data set after retaining the previous destination in MigrationBackups. External audio stays in place. Keep withdrawn editions closed.

### What setup changes
Read the [MIT transition](https://prestodaproducer-commits.github.io/license.html) first. Beta 5 includes the MIT software license. Review START-HERE.html, LICENSE.txt, KnownIssues.md and the third-party notices in Documentation. If Windows reports an unknown publisher or anything unexpected, stop and consult official support. Never bypass security controls. Close all Beta 5 windows. Run the setup file under **Installer** and choose **Install Beta 5**. It adds the launcher with Sample Lab, local application and software catalogs, offline documentation and notices to **%LOCALAPPDATA%\SessionDeck-Beta5-Public**. Windows Start gains **Session Deck Beta 5 (Public)**. Install, Repair and Desktop Mode share one **Return to Session Deck** shortcut. It opens the edition that last created or repaired it. Setup consolidates recognized older links and preserves unrelated ones. Older installers can recreate duplicates. Choose Repair Beta 5 to consolidate them again. No automatic startup, wallpaper change, device provisioning, external software installation or updater is involved.

Keep the ZIP, checksum and setup file together. The EXE under build uses the surrounding files and creates Data on use. Keep the folder together. There is no supported portable application package.

![Earlier Beta 4 setup shown for reference only. Use only the qualified Beta 5 installer.](assets/session-deck-beta-4-setup.png)

### Known SHA-256 values

ZIP

    67C30AE10DD00A3B29D531D38F373904896F82CEB3D93E9D3EC514E17EA925C8

Setup EXE

    DF5D351F6BF5B0ED3FA45225051BF4E6CFD72E83F61D53CDB6148D4CCC05E56F

A matching checksum is an integrity check. It cannot guarantee safety.

### First launch

1. Choose **Session Deck Beta 5 (Public)** in Start. Review the optional import and discovery choices below or choose **Skip / open Home**. Open Settings and return Home. Check F11 with a keyboard.
2. Open DAW Mode → Register application and choose a trusted installed executable if available. Refresh discovery. For a standalone instrument use Instrument Mode. Skip missing tools.
3. Open **Sample Lab → Library → Library locations → Add folder(s)**. Choose a folder of your own short WAV copies. Keep originals read-only. Refresh index. Lower volume and audition one file. See I for format limits.
4. Save changes in Lab and any external host separately. Stop recording. Use **Power → Windows desktop** or tray Quit to exit completely. Desktop Mode alone keeps the launcher running.

### First launch and local discovery

Choose **Skip / open Home** to start making music. **Settings → Discovery & import** reopens the controls. The first check runs locally in the background. It reports apps, standalone instruments, plug-in candidates, enabled and offline samples, drives, FM-1 and earlier public installations. Scanning does not download, launch or install products. Refresh after independent installs. Discovery also runs at startup and at roughly five-minute intervals while active.

![Discovery controls during a local scan in an isolated Beta 4 session.](assets/session-deck-beta-4-discovery.png)

**Applications.** Windows uninstall entries, App Paths, Start links, catalog-related Program Files, ProgramData and local application folders supply candidates. Add a trusted application folder for portables. The scanner limits depth and entries. It compares executable headers, version information where present, catalog names and location evidence. The preferred matching version appears once. Use **Install Center → Locate installed app** to associate a trusted executable manually. Open publisher uses the vendor website. Install separately, refresh, then use Launch installed app. Forget a missing registration under Discovery to remove its reference only. Check authenticity before opening anything.

**Plug-ins.** System and per-user VST3 and CLAP folders are checked. Use VST2 directory for legacy DLLs or add a custom plug-in folder. Instrument Mode offers Refresh plug-ins and Show location. Files are inspected without loading them. A candidate can still be incompatible or a non-plugin DLL. Use a compatible host. Forget folder stops that custom scan without removing files.

**Sample locations.** Choose a suggestion or select a sample subfolder on SSD, microSD or USB. The first index opens Sample Lab. Only authorized folders are indexed. Enable recursion and exclusions in Library locations. Local fixed folders use debounced change hints while Library is open, with periodic reconciliation. Other drives can use Refresh index. Unchanged records retain analysis. An observed rename can preserve metadata. Unobserved renames may appear as an offline item and a new file. Project references may need explicit relinking. Reconnect the same volume or use Library locations → Relink selected folder and check the contents first. Only relink trusted media. Indexing WAV, AIFF, FLAC, MP3, OGG or M4A does not imply editing support. Use supported PCM WAV for editing and playback.

**FM-1.** Locate the exact fm1-live.exe for engine 0.5.1, or add a runtime folder. Choose a verified match or clear the preference to use automatic detection. Add one or more authorized firmware folders. Downloads is optional and requires selection. Refresh devices and files to check .fwsc candidates. Matching bytes appear once. A recognized FM-1 header does not guarantee a valid payload or license. Use Package details to check identity and digest. Folder discovery references files in place. Import .fwsc makes a managed copy. Play only trusted packages. The native tray requires matching Felucca 1.8.4 and engine hashes. Other packages use existing Classic controls where supported. Use the emulator for available presets and the existing state snapshot controls. No emulator, firmware, third-party apps or drivers are bundled or installed.

### Import an earlier public beta

![Optional import with no source selected. Choose a trusted backup or skip import.](assets/session-deck-import.png)

Quit all editions and FM-1. Keep an independent backup. The first normal launch offers detected public Beta 1, 2, 3 or 4 backup data, newest first. Choose a source and confirm import or skip. To import later choose **Settings → Discovery & import → Import on next start**, quit and reopen. Choose folder also accepts a trusted backup of a public installation containing its original PublicPackage.txt and Data. An installation marker is not proof of origin. Never select untrusted data.

Import replaces the destination as one data set. It does not merge two libraries. Settings, manual registrations, favorites, workspace files, projects, snapshots, kits, managed audio, FM-1 imports and virtual saves are staged locally. A consistent SQLite backup preserves supported schema 1 locations, tags, ratings, favorites and collections. External audio and projects remain where they are. Leave earlier installations in place. Matching paths within the old Data folder are adjusted in supported JSON documents. Check references, drivers and missing devices after import. Old binaries, logs and disposable caches are excluded. Allow room for a second copy of managed content.

**Recovery.** Keep the inventory and result under **%LOCALAPPDATA%\SessionDeck-Beta5-Public\MigrationBackups**. Each attempt uses its own folder. The Data subfolder contains the pre-import destination when one existed. If validation fails, close the old app, check the reported item and retry or skip. If interrupted during the swap, reopen Beta 5 for recovery. To restore a prior destination, quit all instances, back up and rename the current Data, then copy the saved Data folder back beside build. Avoid combining databases or replacing individual SQLite files. Restore only a verified backup into a qualified edition. Keep backups private.

## G · Add your own music tools

The caption “All-in-one production for on the go — DAWs, Standalone, VSTs, FM-1, and more!” describes workflows. Only the interface, integrated Lab, launcher, catalogs, documentation, support libraries and setup infrastructure come with Beta 5. The catalog grants no entitlements.

1. **DAWs.** A digital audio workstation records and arranges projects. Obtain a compatible Windows version directly from its publisher. Check processor, storage and license requirements. Install, activate and test it in Windows first. Refresh DAW Mode or register its EXE. Save and reopen a test project in the host.
2. **Standalone instruments and synthesizers.** Choose a standalone edition when you want a launchable app. Install vendor content independently. Test the output and MIDI input before registering in Instrument Mode. A synth offered only as a plug-in needs a host.
3. **VST and VST3.** Follow the vendor's instructions for the host architecture and plug-in folder. Scan in the host and load on a track. Set the VST2 directory in Session Deck where applicable. Refresh plug-ins. Never register a DLL as an application.
4. **Audio interfaces.** Check Windows support and the vendor's required order for driver setup and connection. Connect power, select the device in Windows and start with low volume and shared output. Test ASIO separately in the host when supported.
5. **MIDI.** Connect a compatible controller, install any required official driver and select its input and channel. MIDI carries performance messages. Route them to a sound source and check the audio output separately.
6. **Libraries and other tools.** Obtain rights for audio before importing, recording or sharing. Keep masters and backups separate. Add sample folders inside Lab. For utilities, use a supported shortcut to a trusted executable. FM-1 integration requires separately authorized tools and content.

Examples of official sources include [Ableton Live](https://www.ableton.com/en/download/), [REAPER](https://www.reaper.fm/download.php) and [Focusrite support](https://downloads.focusrite.com/). Install Center can open publisher pages. Validate the destination and current terms. Fresh public installs omit the optional queue worker. Nothing in this workflow automatically acquires third-party programs.

## H · Home and applications

![Home puts installed apps, instruments and Desktop Mode within reach.](assets/session-deck-launch.png)

### Playing the FM-1 keyboard

FM-1 Native Mode now plays a note on the first press. Hold to sustain and release to stop. The last finger on a key ends its note. Rapid strikes retrigger, and canceled touches release the key. Classic Mode uses the external emulator’s own controls. The Native Mode tray requires the supported Felucca 1.8.4 and engine 0.5.1 combination. Obtain authorized files separately.


![Steam Deck · Beta 1 — Home with installed DAWs, recent apps and instruments.](assets/deck-home.jpg)

### Move around
Select a tile and activate it to open its destination. Use **Edit Home**, **Add shortcut** and **Reorder favorites** to organize the rows. Use the tile menu to pin an app, project or firmware entry. The header offers Keyboard, Quick settings, Workspace and Power. Use F11 for fullscreen or windowed mode and Esc to go back. Try the directional pad or stick to move, A to select, B to return, shoulders to switch sections and X for quick settings. Touch targets and controller handling depend on Windows input support.

### DAW Mode and Projects
Open an installed tile to start or return to a DAW. An unavailable tile can open Install Center. Use **Register application** for a trusted local program and **Refresh discovery** after changes. Use Toggle favorite for frequent tools. Create or remove individual Start shortcuts here. Save in the host before using Close running app. A host may ask for confirmation.

Launcher **Projects** browses SSD or microSD projects. Choose Project folder, New project folder or Open selected. Use Open containing folder to inspect the path. File associations and application licenses belong to Windows and the host. Lab Projects separately stores the samples, edits and mappings for your kit.

![Steam Deck · Beta 1 — DAW Mode separates installed launch tiles from setup links.](assets/deck-daws.jpg)

![DAW Mode shows launch tiles for installed software and setup links for missing tools.](assets/session-deck-apps.png)

### Instrument Mode
Use **Register standalone instrument** and **Open selected standalone** for an executable. Refresh plug-ins after installation. Discovery checks common VST3 and CLAP locations. Choose **Settings → Configure VST2 directory** for a VST2 folder. Load a plug-in inside a compatible host. Use **Presets and sessions** to browse presets, then load them in the corresponding instrument. The dedicated Carla route expects a compatible installed tool layout. Register another host as a standalone app if needed.

![Steam Deck · Beta 1 — Dexed selected under Standalone in Instrument Mode.](assets/deck-standalone.jpg)

### Standalone or plug-in?

Choose the standalone entry to open a separate program. A hosted candidate is only a file that the scanner found. Scan the same folder in your DAW or instrument host to confirm availability.

![A search for Surge shows the standalone instrument alongside VST3 and CLAP candidates.](assets/session-deck-formats.png)

![A DLL from a VST2 folder appears alongside VST3 results. Check each file in your host.](assets/session-deck-dll.png)

### FM-1 Emulation

**FM-1.** Locate the exact fm1-live.exe for engine 0.5.1, or add a runtime folder. Choose a verified match or clear the preference to use automatic detection. Add one or more authorized firmware folders. Downloads is optional and requires selection. Refresh devices and files to check .fwsc candidates. Matching bytes appear once. A recognized FM-1 header does not guarantee a valid payload or license. Use Package details to check identity and digest. Folder discovery references files in place. Import .fwsc makes a managed copy. Play only trusted packages. The native tray requires matching Felucca 1.8.4 and engine hashes. Other packages use existing Classic controls where supported. Use the emulator for available presets and the existing state snapshot controls. No emulator, firmware, third-party apps or drivers are bundled or installed.
This page controls a separately supplied compatible emulator. The dedicated route expects the matching fm1-live runtime and authorized .fwsc packages. Neither is included. With compatible tools in place, refresh devices and files, choose the package and preset, use the on-screen strip and pads, then **Save state snapshot**. Use **Recall state snapshot** to restore a saved virtual state. Back up virtual saves before importing. These controls concern software emulation. They do not install hardware firmware. Without those tools, leave the page with Home.

![Configure the VST2 directory and choose separate FM-1 runtime and firmware folders.](assets/session-deck-folders.png)

![Steam Deck · Beta 1 — Installed FM-1 package list and MIDI choices. No firmware is running in this view.](assets/deck-fm1.jpg)

### Audio & MIDI and Performance
Use **Refresh devices** after connecting an interface. Check Windows output, input, peaks and volume before choosing a profile. Select an input, output and channel, monitor input, then start or stop a MIDI route. Avoid feeding an output straight back to its input. Save useful profiles. Windows volume controls change the Windows level. Performance shows processes and available power profiles. Changing a power profile affects Windows and can affect battery life.

### Settings, Workspace and desktop return
**Settings → About & version → User manual** opens the shorter guide shipped with Beta 5. Appearance toggles reduced motion. Startup behavior changes how the Start shortcut opens. Manage Windows startup apps opens Windows settings. Set telemetry rate changes local status polling. Updates opens Windows Update. Session Deck automatic updates remain off.

Use **Workspace** to select open windows, adjust the split and save a preset. Open the external app first. If a window is missing, restore it on the current display and try again. **Desktop Mode** leaves the launcher running. Resume via Return to Session Deck on the desktop, tray menu or a configured controller return shortcut. Use **Power → Windows desktop** or the tray Quit command to exit. Save each external app separately.

![Workspace offers split layouts, window switching and Return to Session Deck.](assets/session-deck-layout.png)

![Desktop Mode settings include Create desktop return shortcut.](assets/session-deck-desktop.png)

### Install Center
Search by product, format, vendor or license and check the publisher directly. A catalog listing is information, not an installation or entitlement. **Open publisher** accepts HTTPS pages. Some links may be unavailable. Use Locate installed app for a trusted program and Launch installed app to open it. The optional queue worker is separate. Use the publisher's own installer and refresh discovery. Product prices, terms, update information and Windows support may change.

![The Installed filter shows the selected app and Launch installed app button.](assets/session-deck-installed.png)

## I · Sample Lab

**First kit.** Back up the source folder and your projects independently. Try a short copy in Library → Sample Editor → Chop → Sampler. Save a new project, verify its references, then export a copy. The percussion shown here is test material. No samples ship with the app. Hardware recording, monitoring, ASIO, controller response and transfer to external hosts remain partially qualified.

### 01 · Library

**Sample locations.** Choose a suggestion or select a sample subfolder on SSD, microSD or USB. The first index opens Sample Lab. Only authorized folders are indexed. Enable recursion and exclusions in Library locations. Local fixed folders use debounced change hints while Library is open, with periodic reconciliation. Other drives can use Refresh index. Unchanged records retain analysis. An observed rename can preserve metadata. Unobserved renames may appear as an offline item and a new file. Project references may need explicit relinking. Reconnect the same volume or use Library locations → Relink selected folder and check the contents first. Only relink trusted media. Indexing WAV, AIFF, FLAC, MP3, OGG or M4A does not imply editing support. Use supported PCM WAV for editing and playback.

![A fresh library with an empty index. Choose Library locations at the upper left to add your own samples.](assets/session-deck-library.png)

Use **Library locations → Add folder(s)** for one or more folders. Check subfolders, exclusions and read-only status in Edit selected folder. Use **Refresh index** after changes. Search by name, pick a location and sort order, then narrow with Filters. Use ratings, tags, favorites or smart collections to recall a group. Browse folders has its own scrolling region. Clear folder and search to widen the view.

Scroll inside the results to move through the virtualized list. The range shows which items are visible. Drag the inside thumb to jump, or use up and down with list focus. A activates and left or right leaves the list. The far-right scrollbar moves the page. Select a PCM WAV to see the waveform and tap to seek. Set automatic audition, gain and looping in Preview settings. Mark several files for **Assign to pads** or **Send To**.

> An index references files. A confirmed move or rename can change the original and break other projects. Keep source folders read-only. Work on copies. For storage changes, verify a copy first and use Relink selected folder. Back up the library database before major changes.

### 02 · Record

![Select a source and location before starting a take.](assets/session-deck-record.png)

Select **Source and format**, then **Name and folder**. Use **Start recording** and **Stop and save**. Wait for the WAV path and review clipping or gap warnings before leaving Lab. Play the take, send it to Sample Editor or Chop, or assign it to a pad. Recording can continue across Lab pages.

The Sample Lab mix captures before master gain, including when muted. All output may include other apps. App capture requires Windows support. Capture only permitted material. Monitor + record is for an isolated input with headphones. Avoid loopback monitoring. The take limit is 16 million interleaved samples or 32 MiB, whichever comes first. Save long sessions in shorter takes. Use Recover take after an interruption.

### 03 · Sample Editor

![Drag on the waveform and audition the selected region.](assets/session-deck-editor.png)

Library can index WAV, AIF, AIFF, FLAC, MP3, OGG and M4A. For waveform editing, audition and pads, choose an online mono or stereo **integer PCM WAV** at 8, 16, 24 or 32 bits, 8–192 kHz and no more than 32 MiB. For floating-point WAV or compressed sources, create a compatible copy in your audio editor first. Keep the original.

Choose a sound in Library or a saved take. Select range and drag on the waveform. Zoom, pan and use **Play selection** to check endpoints. Try **Crop to selection** or **Set loop from selection**. In **Process audio**, set gain, fades, silence trimming, reverse, normalization and pitch. Keep the original channel count and rate or choose mono or stereo and a target sample rate. Use Undo, Redo, variations and A/B original to compare. **Save As WAV** renders a new file. Keep the recipe and source for later revisions.

### 04 · Chop

![A synthetic percussion fixture with four slices. The highlighted interval can be auditioned before assignment.](assets/session-deck-chop.png)

Use **Insert chop**, drag a marker or choose **Chop modes** for transients, silence or grid divisions. Lazy Chop places markers during playback. Audition a slice before removing or merging boundaries. Arrange slices to move, duplicate or drop steps from the sequence. **Assign current slice** sends one interval to a pad. Use **Assign all slices** for the sequence, or Export all slices for separate files.

### 05 · Warp

![An anchor maps the selected audio to a new time.](assets/session-deck-warp.png)

Use **Sync crop to beats** to enter the beat count in the crop and target BPM, or set the source and destination tempo. Keep anchors in time order and compare stretch with repitch. Repitch changes pitch with speed. Compare the loop at the target tempo before rendering. Save warp and Load warp recall the timing map. Check the rendered WAV in the destination project.

### 06 · Sampler

![Four slices assigned to the first four pads of Bank 1. The example percussion is test data only.](assets/session-deck-sampler.png)

Select a bank and pad. Choose **Pad settings** for one-shot, gate, looping or chromatic playback. Use velocity layers for different strengths. Set MIDI device and note/channel, then **Learn selected pad** and play a control. Save a controller profile or store the mapping in the project. Use Stop all pads or MIDI panic for sustained notes. Save kits through Kit files / templates.

### 07 · Kit Generator

![Kit Generator shows the active pad and bank.](assets/session-deck-kit.png)

Start with a Library search. Choose a seed to repeat a selection, lock the pads you want to keep, then generate or randomize one pad. Check duplicates and missing sounds. Batch pad settings apply to a range. Save a generator preset to reuse the choices. Pack a portable kit only when you may copy the source audio.

### 08 · Projects
Use **New**, **Open**, **Save** and **Save As** for named .labproject files. Choose **Snapshot** before a major edit and **Recall snapshot** to go back. Verify audio checks references. Reconnect storage or relink matching sources before saving a recovered copy. A **Portable project** collects audio into a .labpack. Open only trusted files. A production session can recall mapping and workspace details. Save DAW state inside the host.

![Save a project, recall a snapshot or make a portable copy.](assets/session-deck-lab-projects.png)

### 09 · Export

![Export lists items waiting for transfer.](assets/session-deck-export.png)

Send a selection, processed copy, slice, kit, controller profile or project to the export queue. Choose **Configure folders** to set the transfer destination. Drag into a compatible host or use **Open transfer folder** and import there. **Host WAV / SFZ** creates a new folder of samples and mapping material. Check the generated import notes, channel assignments and MIDI mapping in the host. Keep all related files together.

### 10 · Settings

![Lab Settings controls output and preview behavior.](assets/session-deck-lab-settings.png)

Start with shared WASAPI. Select output, buffer, master gain and mute. Preview settings control audition separately. Make one change at a time and return to shared output if a device is busy. For ASIO use a compatible driver and its preferred buffer. Recheck Record input after changing hardware. Library locations also provides database backup, restoration and cache management.

## J · Repair, removal and project recovery

### Make and verify a backup
Stop and save active takes. Save Lab and host projects separately. Close Beta 5. Copy **%LOCALAPPDATA%\SessionDeck-Beta5-Public\Data** as a whole to a dated backup outside the installation. Include any external originals, recordings, project folders and settings you depend on. A normal project references audio. If using a portable project, keep its source too.

Compare the file count and sizes of both trees. Check SHA-256 for critical files on both sides, including preferences.json, SampleLab\library.sqlite and named projects. In PowerShell, substitute the full path of each file below. Keep the original until its copy matches.

    Get-FileHash -Algorithm SHA256 -LiteralPath 'full path to file'

### Resume a session
Lab checks for recovery saves every five seconds during work. A previous good recovery may be available if the current file is damaged. Check **SampleLab\Projects\Recovery.labproject** under Data. Use Projects → Open on a trusted saved copy, or Recall snapshot. Run Verify audio, reconnect drives, then Save As under a new name. In Record, Recover take reads an inactive .labtake checkpoint and writes complete frames to a new WAV. The last packets may be missing.

### Reinstall and restore settings
For program damage, repair first. For rollback, quit and remove via the matching installer. Keep withdrawn editions closed and continue in Windows. Setup does not undo changes in other apps, Windows settings or source files.

To restore Beta 5, verify and reinstall the same public package. With Beta 5 closed, keep the current Data folder as a separate dated backup, then copy the entire verified Data backup into its place. For settings alone, save the current preferences.json and restore a known-good copy. The app also attempts preferences.json.previous when the current JSON is unreadable. Never merge live SQLite files. Reopen the public Start entry and check project paths before saving. Use Library locations → Restore library database only with a verified index backup.

### Desktop
Public setup leaves startup and wallpaper unchanged. If you selected an image yourself, keep a permanent copy of your prior wallpaper and restore it through Windows Settings → Personalization → Background. Uninstall does not restore manual wallpaper changes or reposition desktop icons.

### Repair or uninstall

Close every Beta 5 instance first, including minimized windows. Earlier installations retain separate Start entries and data. Close the other version before switching. Beta 5 uses a separate installation folder. Compatible older system tools may supply catalogs and optional integrations. Conflicting catalogs, mismatched package files or occupied links can stop installation. Import compatible settings and an index on first launch or choose Import on next start. See F for recovery.

Reopen the same installer. **Repair Beta 5** verifies matching files and restores missing ones. It refuses different contents. After interruption, rerun setup. Use Install if no package record exists. An unfinished temporary file may remain. Preserve it until the working installation and data have been checked. For altered program files, back up the whole public folder, choose **Remove Beta 5**, keep changed files outside the install path and reinstall. Never discard Data to fix a program file.

Choose **Remove Beta 5** and confirm to remove matching program files and owned links. Data, edited files, external content and unrelated shortcuts remain. Empty folders can remain. For a later beta, save and back up first, verify the new download, follow its migration notes and keep this installer for rollback. Never unpack a new version over Data.

## K · Return to SteamOS

> **Restoring stock SteamOS can permanently erase Windows, Session Deck, recovery partitions and every local project.** This is a separate Valve procedure. Session Deck cannot perform or undo it.

### Prepare recovery media

1. While Windows still works, follow J. Include projects from every host, samples, exports, license records, personal files and game saves. Keep encryption recovery details securely offline. Check backup copies from another machine. Disconnect backup and microSD. Keep your Windows media separate.
2. On a working PC, open [Valve's installation and repair page](https://help.steampowered.com/en/faqs/view/65B4-2AA3-5F37-4227). Follow its current recovery image link for **Deck**. Avoid the Frame image or a mirror. Download the recovery file to the PC.
3. On Windows use Rufus linked by Valve. Connect only the spare blank recovery USB of at least 8 GB. **Writing the image erases that USB.** Confirm its device name and capacity. Select the recovery file as the boot image, verify the destination again and start. Wait for completion, close and safely eject. Label the drive. For other systems see Valve's media instructions.

### Boot recovery

4. Fully shut down the Deck. Attach power and the recovery USB via a compatible adapter or hub. Hold Volume Up, tap Power, release Volume Up at the chime, then use the D-pad and A to choose Boot Manager → EFI USB Device for the recovery stick.
5. Wait through the dark screen for the desktop. Use trackpad and trigger, touch or a mouse. If it never loads, check power and the USB image. Stop if the displayed options or device differ from Valve's current instructions.

### Choose the operation

Read [Valve's recovery options](https://help.steampowered.com/en/faqs/view/1B71-EDF2-EB6D-2BB3). Rollback applies to an existing SteamOS installation. Reset and erase options can remove local data. A repair option may attempt to preserve an existing SteamOS system. Recovery tools can modify boot information. Neither is a safe way to preserve Windows during a full return.

> **Full wipe ahead.** Check that the backups work, the device is yours to erase and all other storage has been disconnected. Cancel if uncertain.

6. To replace Windows completely, choose **Wipe Device & Install SteamOS** on the recovery desktop, verify the target and confirm the wipe. Allow installation to finish on power. Follow the prompts for restart and USB removal. Expect the SteamOS welcome screen.
7. Choose language and network, complete updates and sign in to the original Steam account. Reinstall games and let each supported title sync. Check timestamps before resolving conflicts. For other saves, quit the game, preserve any newer local files and restore the compatible copy to the developer's documented location.
8. Copy compatible documents and audio back in Desktop Mode and open them before retiring any backup. Keep Windows installers, Session Deck Data and Windows-only project dependencies archived for a Windows environment. Recovery does not convert them into native SteamOS applications.

## L · Qualification and known limits

Beta 5 verifies the optional FM-1 catalog helper, checks freshly extracted build tools and recognizes trusted Beta 4 backups for migration. Sample Lab remains integrated. Automatic updates remain disabled. The software checks used synthetic audio, plug-in candidates, test application paths and an FM-1 header. Real firmware playback and physical controls were outside this run.

The installer is unsigned. Production certification remains on HOLD and the updater is disabled. Automated checks do not establish physical touch or audio performance. Hardware controls, docking, scaling, external interfaces, ASIO, MIDI, sustained recording, storage and third-party compatibility remain partially qualified.

**Public distribution verified and live. Production certification on HOLD. Production updater disabled. Installer unsigned.**

- **Historical Beta 1 qualification** • 223 of 310 functional requirements and 2 of 19 physical cases have formal passes. The other 87 functional requirements and 17 physical cases remain partially verified or blocked. All 17 automated stages passed within their tested scope. This beta has no production certification. Keep backups before working on important projects.
- **Input and display** • Touch, controller repeat, docking, sleep and Windows scaling need broader evidence. Compact rails scroll. The touch keyboard can obscure fields. Desktop icons may overlap a centered logo.
- **Observed performance** • Some rapid scrolling frames ran late in software tests.
- **Storage** • Removable-drive changes, very long paths and Explorer responsiveness can vary. Indexing takes time. A confirmed move or rename affects real files.
- **Audio** • External interfaces, ASIO configurations, exclusive modes, sustained playback, MIDI disconnects, monitoring, capture and latency remain device-dependent. Interrupted takes may lose audio.
- **External tools** • Catalog entries may be outdated. A fresh install has no vendor tools, queue worker, dedicated Carla package, FM-1 runtime or firmware. Publisher links, host import, drag-and-drop, session recall and emulator workflows depend on separate software. Slice ordering and MIDI exchange are available. This release makes no claim of a standalone multitrack sequencer.
- **Discovery and migration** • Detection is best effort. Missing drives and unsupported versions need manual attention. Import only compatible official data. Keep your backups and check project references. Legacy installers can recreate versioned return shortcuts. Repair Beta 5 to consolidate them.
- **Installation** • The package is unsigned. Older system-wide tools can supply the catalogs in preference to the local copies. Use one Beta 5 instance at a time. Sign-in text refers to systems with an earlier installation. Technical folder names may retain older identifiers.
- **Updates and rollback** • Production updating is on hold. Reinstall manually. Removal keeps data, changes made in external programs and any manually selected wallpaper.

### Reference and scope
The reference is a Steam Deck LCD running Windows 11 x64, 16 GB RAM and a 1280 × 800 display with internal and removable storage. An earlier launcher was demonstrated on that configuration with an earlier installer. Home, opening Library, showing 2,713 entries, returning and normal exit were observed. That library is not supplied. The public installer is verified separately in a Windows test environment.

### Displays and controls
Automated Windows tests cover 1280 × 800 and larger and smaller windows. Checks at 1024 × 640 and 853 × 533 approximate the space available at 125% and 150% scaling. Actual display scaling, docks, multiple monitors, touch accuracy, keyboard clearance and physical controller repeat remain unqualified. Try F11 or a larger window if compact controls are hard to reach. Mouse and keyboard navigation are available alongside touch and compatible controller input.

### Devices and hosts
Use working Windows audio and MIDI drivers. Shared WASAPI is the starting point. Exclusive WASAPI and ASIO can conflict with other apps. Driver clocks and preferred buffers matter. USB interfaces, real MIDI routing, latency and capture quality vary. Connect a device before selecting its ports. Stop recording before disconnecting anything.

Other Windows 11 x64 PCs may work but have not been qualified as target devices. Native SteamOS, Linux, ARM and 32-bit Windows are outside this release. Session Deck is a Windows application. It does not replace Windows. DAWs, VST hosts, instruments, samples, drivers, firmware and emulators are separate. No universal compatibility or third-party endorsement is implied.

## M · Troubleshoot and get help

### Windows, drivers and USB

These are diagnostic suggestions. For a missing setup disk or uncertain Windows eligibility stop before deleting anything. Recheck A through E and official media. For a blank or rotated desktop, try Windows Display settings and recommended scaling. Reconnect one known-good display at a time. Check power, cable, driver warnings and model before changing a dock or interface. Save work before reconnecting peripherals.

### Touch, controller and audio interfaces

Compare a missed tap with a mouse click and F11. Check the active window, Windows recognition and controller mapping. Try a wired keyboard while diagnosing. For ASIO, confirm the correct vendor driver, matching sample rates and preferred buffer. Close other audio clients and compare shared WASAPI. Try the interface directly or with sufficient hub power. Stop capture before unplugging. Record the configuration that works.

### Setup fails or the launcher will not open
Check the checksum, fully extract to a short local path, check space and close all Beta 5 windows. Verify the platform, shortcut folders and .NET Framework. Policy blocks should be respected. Resolve a link conflict by preserving the old shortcut under a different name. If setup identifies an incompatible catalog, keep the existing installation intact. Do not replace system tools to force the install.

Open the public Start entry. Check the tray in case another copy is active. Use Repair for missing files. For persistent failures, back up Data, read launcher.log if present and follow Recovery. A missing program record or changed component calls for a verified reinstall, never an overwrite of your projects.

### Missing app, plug-in or sample
Use DAW Mode → Refresh discovery or register a trusted executable. For a plug-in, verify its format, folder and installed host. Dedicated tool buttons can be unavailable even when the vendor's standalone app works.

In Library, clear search, folder and filters, choose All locations and check exclusions and permissions. Reconnect the original drive. Choose the correct volume in storage preferences if needed. Use Library locations → Relink selected folder after a path change, then Refresh index. Allow indexing to finish. For a stalled scan try a small local PCM WAV folder, review permissions and shorten deep paths. Back up the database before restoration.

### Scrolling or keyboard trouble
Move the pointer or finger inside the results before scrolling. Use the inner thumb for rows and the far-right thumb for the page. Focus the list before directional navigation. Scroll the rail for more commands. Dismiss the touch keyboard or switch to fullscreen to expose a covered control.

### No sound, interrupted audio or missing MIDI
Lower volume before changing devices. Check Windows output, Sample Lab output, mute, master and preview gain. Close competing exclusive clients. Try shared WASAPI and a larger buffer. Confirm input and format in Record. If a port disappears, stop the route, reconnect, refresh devices and reselect both ports and channel. Check pad mappings. Use MIDI panic for stuck notes.

### Recovery, wallpaper and removal
For a failed save, keep the original and try Save As on local storage. Use the recovery file or a snapshot before starting new work. If the wallpaper was changed manually, reselect the previous image in Windows Personalization. If removal is blocked, quit via the tray, reopen the matching setup and choose Remove Beta 5. See Recovery for retained files.

### Feedback and privacy

**[Join the Session Deck Facebook group](https://www.facebook.com/groups/1400693771946377)** to share music, setups and tutorials, ask questions or suggest a workflow. Use [GitHub Discussions](https://github.com/prestodaproducer-commits/session-deck/discussions) for technical help, modding and development.

[Report a bug](https://github.com/prestodaproducer-commits/session-deck/issues/new?template=bug_report.yml) · [Request a feature](https://github.com/prestodaproducer-commits/session-deck/issues/new?template=feature_request.yml) · [Support](https://prestodaproducer-commits.github.io/support.html)

Public issues are visible to everyone. For vulnerabilities use **blackeclipsesoftware@gmail.com** privately. Never post credentials, license keys, identifiable details, private audio or unreviewed diagnostics.

Choose **Quick settings → Beta Feedback & Diagnostics**. Enter a concise description, expected behavior and actual result. Select severity and include a screenshot only if useful. The report is saved locally in **Data\BetaFeedback**. This action does not submit the ZIP. Open and review it first.

### Where work is stored
**%LOCALAPPDATA%\SessionDeck-Beta5-Public\Data** contains preferences.json, its previous revision when available, the SampleLab folder, firmware imports and state when used, and local diagnostic data. SampleLab\library.sqlite indexes paths and metadata such as favorites, tags, categories and scan state. Analysis may compute content hashes and cache derived audio or waveforms. Projects, snapshots, edits, kits, controller mappings, take checkpoints and collected audio can reside under SampleLab. Recording and export destinations can be elsewhere.

Application discovery reads Windows registration data, configured locations, installed programs, plug-in folders and optional tool state. Compatible tools may use **%LOCALAPPDATA%\SonusDeck\Software**. Launcher projects can use **Music\SONUS Projects** or removable storage. A configured folder can be networked or synchronized by other software.

### Diagnostics and connections
Errors can go to **Data\launcher.log**. Discovery reports, when generated, can contain software and device information under Data\logs. Quick settings feedback creates a local ZIP in **Data\BetaFeedback**. Diagnostics and screenshots can expose personal details. Review before sharing.

The launcher checks local network availability and process, device and performance information. The telemetry rate control affects local polling. Source review found no automatic analytics upload or production updater in this package. Publisher pages, separately installed catalog tools, Windows services, network locations and launched apps can communicate independently. No complete network trace or guarantee of isolation is provided.

### Retention
Setup leaves data on removal. Retain backups and manually manage files you no longer need after checking project references. A portable kit, project, recording or export can contain actual audio. Only share material you have permission to distribute.

## N · Licensing transition and notices

Beta 5 includes the MIT license for eligible first-party code. Official artwork stays reserved and dependencies retain their own terms.

Black Eclipse Software LLC makes the eligible first-party software for Session Deck 1.1.0-beta.1 and integrated Sample Lab available under the [MIT License](https://prestodaproducer-commits.github.io/LICENSE.txt). This announcement supersedes the original proprietary evaluation terms for that software, including eligible code in the December 30, 2026 official binaries. The historical installer, bundled guide and license still show the original terms. The ZIP and its SHA-256 remain unchanged. No reinstall is needed.

The first public source edition, **1.1.0-beta.1-source.1**, derives from the frozen application tag v1.1.0-beta.1 at 937ad26260012aa4d4e13a477a2259a5cbdd3def and public setup revision 2. It covers the launcher, integrated Sample Lab, first-party build, setup and test code, community build documentation and neutral badge. The source edition followed the original release. It does not expose private repository history.

MIT allows use, modification, commercial and noncommercial redistribution of source or binaries, forks, sublicensing and sale. Include the copyright and permission notice in copies or substantial portions. You may keep changes private. No individual approval or royalties are required. Black Eclipse Software LLC retains its copyright. Contributors retain theirs and submit their contributions under MIT.

Official visual assets and publisher marks remain reserved under the [branding policy](https://prestodaproducer-commits.github.io/branding.html). Third-party libraries retain their original licenses. Catalog references convey no rights in vendor products. Use neutral artwork for independently distributed packages. Link to the [official download page](https://prestodaproducer-commits.github.io/install.html) for the preserved branded release.

### Third-party notices

NAudio.Asio, NAudio.Core and NAudio.Wasapi 2.2.1 are MIT licensed. Package metadata credits Mark Heath in 2023. The upstream license preserves the 2020 notice. See [NAudio-LICENSE.txt](https://prestodaproducer-commits.github.io/notices/NAudio-LICENSE.txt).

Microsoft.Win32.Registry 4.7.0 is MIT licensed. See [Microsoft-LICENSE.txt](https://prestodaproducer-commits.github.io/notices/Microsoft-LICENSE.txt) and [Microsoft-Package-Notices.txt](https://prestodaproducer-commits.github.io/notices/Microsoft-Package-Notices.txt). Keep these notices with the libraries.

Build tools are fetched separately from NuGet. Microsoft.Net.Compilers.Toolset 4.12.0 and Microsoft.NETFramework.ReferenceAssemblies.net48 1.0.3 remain subject to the terms and third-party notices in those packages. They are not redistributed as source or installed with the launcher.

Windows, system components, device software, host applications, firmware, plug-ins and audio remain subject to their suppliers' terms. Catalog metadata references external products only. No endorsement by Valve, Microsoft or any listed vendor is implied.

### MIT License

Copyright © 2026 Black Eclipse Software LLC

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## O · Build the community edition

### What you are building

Session Deck 1.1.0-beta.5 uses C# and Windows Forms on .NET Framework 4.8, with Windows SQLite, Windows APIs and integrated Sample Lab. The source edition produces a working unofficial x64 launcher and a separate per-user installer. The preserved official download uses its original icon, name and help files. Do not use this build to repair an official installation.

Use Windows 11 x64 with .NET Framework 4.8.x and PowerShell 7, plus Git for contributions. Use a standard test account, short writable paths and a trusted, clean checkout. No signing certificate, IDE, API key or private environment variable is needed. Use [Microsoft PowerShell](https://github.com/PowerShell/PowerShell/releases), [Git for Windows](https://git-scm.com/download/win) and the [Session Deck repository](https://github.com/prestodaproducer-commits/session-deck).

### Restore, compile and test

1. Extract the MIT source snapshot into a short folder, or run **git clone https://github.com/prestodaproducer-commits/session-deck.git** and change to the session-deck folder. The automatic website archives on GitHub contain the site. Open PowerShell in the source folder containing LICENSE, build and src. Read the build scripts and manifest before running them.
2. Run the commands below one at a time. Use only trusted scripts allowed under your local policy. The first build requires NuGet access unless you supply a complete cache. Never disable Windows protections to fix a blocked build.

```powershell
.\build\Build.ps1
.\tests\Smoke.ps1
```

3. Build.ps1 uses Fetch.ps1 to download six pinned NuGet packages into .cache, checks their SHA-256 digests, checks four extracted DLLs and compiles with Roslyn 4.12.0 and the net48 reference assemblies 1.0.3. It embeds NAudio Core, Wasapi and Asio 2.2.1 and Microsoft.Win32.Registry 4.7.0. The original notices accompany them. Verify the package IDs, versions, paths and upstream licenses before changing any pin.
4. To build offline, provide the six original files under the exact File names from build/manifest.json in a trusted directory. Run **.\build\Build.ps1 -Cache C:\sd-cache** with your own directory. A digest mismatch stops the build. Check the upstream version and obtain a fresh trusted package. Never edit a hash merely to pass a failed check.
5. Expect hashes for **out/build/DeckMod.exe** and **out/Unofficial-Setup.exe**. Smoke.ps1 runs the existing handheld logic and synthetic Sample Lab fixtures, then compares all 15 embedded setup resources against the build output. Expect three PASS lines. No physical device or installation is involved. Shorten the checkout and temporary folder if the old framework hits its path limit.
6. Close other launchers before running out/build/DeckMod.exe in your test account. Leave out/config, docs, notices and Guide.html alongside build. Keep personal audio outside the checkout. Use throwaway sample copies. Live controls can affect Windows, files, devices, shortcuts and external applications. The launcher is not a security sandbox.

### Debug and trace changes

Run **.\build\Build.ps1 -DebugSymbols** to create portable symbols. Attach a managed .NET Framework debugger to DeckMod.exe, set a breakpoint in Program.Main for startup or Launcher.Navigate for routing, and reproduce the smallest case. For startup debugging, launch the EXE under the debugger with its build folder as working directory. Inspect the exception and sanitized Data/launcher.log locally. Compare with an unchanged source build and rerun Smoke.ps1 after the fix.

The original snapshot starts from tag v1.1.0-beta.1, commit 937ad26260012aa4d4e13a477a2259a5cbdd3def. It includes the 67 launcher source units and derives setup from public packaging revision 2. Differences include neutral artwork, unofficial metadata and window identities, local catalog priority, separate installer locations and a community help pointer. Historical identifiers remain for compatibility. The original provisioning wizard, vendor packages, private fixtures, personal data, official artwork and development history are outside the release. No byte-identical reproduction is claimed.

## P · Modify the interface and Sample Lab

### Follow a launch from the first click

- **Launcher.cs** contains Program.Main and the partial Launcher form. Follow Navigate to see section dispatch and Lab routing. Home.cs, HomeCarousel.cs and HomeEditing.cs handle rows, focus, favorites and shortcuts. Sections.cs builds application pages and LaunchApp handles the selected tile.
- **Core.cs** defines Preferences and MusicApp. Core.Discover reads config/applications.json, looks for installed programs, merges supported catalog results and valid registered paths, then returns choices. A missing executable leaves an unavailable entry that can lead to Install Center. SoftwareCatalog.cs handles the separate software-catalog.json metadata and publisher links. No worker or third-party installer ships here.
- **Preferences** live under Data beside build. Fullscreen, ReduceMotion, PollMilliseconds, Vst2, Favorites, Applications, Libraries, LabBackend and PreviewVolume are examples. Prefer the UI to editing preferences.json. Exit before backing up or restoring that file. Never commit personal settings or raw library databases.

### Three verified edits

Use a separate branch and keep a clean copy for comparison. These three edits were built together and passed the fixture checks. The color and title were also read from the compiled assembly. No physical display testing is implied.

1. **Theme.** In src/ConsoleDesign.cs find Theme.Amber and change Color.FromArgb(237,96,0) to Color.FromArgb(0,125,140). Rebuild and check the accent. Review contrast against Canvas and Surface and inspect focused controls. Cyan and Blue also supply text colors.
2. **Title.** In src/BuildIdentity.cs change the Name constant from Session Deck Beta 5 (Unofficial) to Studio Test (Unofficial). Rebuild to change the main window and tray label. For a distributed fork also customize the assembly title, product and About heading there. Keep the version and authorship accurate.
3. **Badge.** In src/Brand.cs change DrawRectangle(p,11,11,14,14) to DrawEllipse(p,11,11,14,14). The neutral MIT symbol becomes a ring inside a circle. Symbol draws in a 36-unit square. Review both compact and wide labels in Draw. The caption layout splits at DAWs, so update the split logic if that word changes.

### Personalize the package

Brand.LoadIcon reads the executable icon. Provide an original multi-size ICO and add an explicit /win32icon argument to each desired compiler invocation in Build.ps1. The default build requires no external logo. Setup.cs controls Product, Channel, assembly metadata, window title, LocalApplicationData subfolder and the Start name. ReturnShortcut.cs controls the shared desktop name and migration rules. Give your fork unique values, package marker, launcher mutex and window messages. Keep Setup and Launcher.cs synchronized. If changing the EXE name update the build, smoke check and Files array together. Confirm installation and removal only in a disposable profile before distributing your own package. Wallpaper stays a user choice under Windows Personalization.

### Add or adjust an application

For one local program choose DAW Mode → Register application or Instrument Mode → Register standalone instrument. Select a trusted EXE and refresh discovery. For a shared catalog change, copy a similar object in config/applications.json. Replace Name, Publisher and Source with verified vendor details, set Extensions to the applicable project extension and leave unused Content and Plugins arrays empty. Use valid JSON and avoid hard-coded account paths. Generic name matching uses the executable stem, ignoring case. A few applications have explicit rules in Core.Matches. Review collisions before changing an existing name. Check behavior when absent as well as present. Catalog links must never supply keys or vendor files.

### Add a control using the existing structure

Start with a related button in Sections.cs. Trace the action to its handler and existing navigation target. Reuse the control factories and focus order. For a new section wire its visible label, selection, Navigate branch and back path together. Preserve scroll position, keyboard focus, compact layouts and cancellation. Update instructions and exercise empty selections and missing files. There is no external plug-in API for launcher UI.

### Inside Sample Lab

LabShell.cs connects Library, Record, Sample Editor, Chop, Warp, Sampler, Kit Generator, Projects, Export and Settings. LibraryIndex.cs and LibrarySql.cs maintain scan and index state. LibraryStorage.cs handles locations. SampleResults.cs owns virtual results. PreviewWaveCache.cs and SamplePreview.cs serve display and audition. Keep list scrolling independent of the outer page. Test empty, long and filtered lists plus reconnect and relink behavior.

Follow RecordPage.cs, LabCapture.cs and TakeRecovery.cs for capture and recovery. SampleRecipes.cs, EditState.cs and SampleDsp.cs describe edits. SamplerPage.cs, SamplerAudio.cs and KitGeneratorPreset.cs manage pads and kits. LabProject.cs and ProjectPageLab.cs handle saved state. SliceExport.cs and KitInterchange.cs cover exchange. Extend SampleValidation.cs with synthetic input for changes to processing. Preserve originals and verify round trips, cancellation, unavailable devices and previous preferences.

### Share a change or return to the official release

**[Join the Session Deck Facebook group](https://www.facebook.com/groups/1400693771946377)** to share music, setups and tutorials, ask questions or suggest a workflow. Use [GitHub Discussions](https://github.com/prestodaproducer-commits/session-deck/discussions) for technical help, modding and development.

Run both commands in O. Follow the [community packaging guide](https://github.com/prestodaproducer-commits/session-deck/blob/main/BUILD.md) to generate the ZIP and checksums. Check the diff, remove personal paths and use original test material. Submit a focused patch through the contribution route, with reproduction steps and test scope. MIT permits commercial and noncommercial forks, closed modifications and redistributed builds. Include the copyright and MIT permission notice with copies or substantial portions. Retain all applicable third-party notices. Keep official artwork separate and identify the independent publisher. Ship only intended outputs, never the entire working folder or caches.

To return, save projects separately and exit the mod. If installed, remove it with its matching unofficial setup. Preserve its Data directory. Open the official edition from Start or reinstall using F. Restore only a verified, compatible official backup as described in J. Avoid overwriting official settings with fork data.

### Discovery and migration development

The partial Core in src/Discovery.cs combines catalog entries with Windows installation evidence. Keep the scan local, shallow and bounded. Plug-in architecture comes from PE headers. Never load a plug-in in the scanner. DiscoveryPage.cs combines results and exposes folder controls. LibraryUpdates.cs uses debounced local notifications as hints for the existing SQLite scanner. Keep Volume + Relative identity separate from the displayed path.

Migration.cs runs before the launcher or its database services open. It accepts supported earlier official public markers with data, verifies installed version metadata, prevents concurrent source launches, stages a separate snapshot and validates the database contract, projects and preferences. Backups use the same parent volume as Data. Never reuse an official marker or enumerate arbitrary forks automatically. When changing schemas, test old, new, corrupt and interrupted states before enabling import. Keep user paths, firmware, inventories, migration records, samples and profiles out of source control.

Run tests/Smoke.ps1 in a clean checkout. DiscoveryTests.cs uses temporary folders, synthetic registry values, a local Start shortcut fixture, PE samples, a mock runtime digest, synthetic .fwsc headers and disposable SQLite databases. It exercises migration, rollback, a failed commit and interrupted-start recovery. The fixture does not certify hardware or real firmware execution.
