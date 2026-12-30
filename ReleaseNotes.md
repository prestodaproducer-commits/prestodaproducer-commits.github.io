![Session Deck Amber Showcase](https://prestodaproducer-commits.github.io/assets/branding/session-deck-amber-showcase.jpg)

**Session Deck with integrated Sample Lab · 1.1.0-beta.2 · 30 December 2026 · Black Eclipse Software LLC**

FM-1 Native Mode now plays a note on the first press. Hold to sustain and release to stop. A note stops when the last finger lifts. Rapid strikes retrigger, and canceled touches release the key. Classic Mode uses the external emulator’s own controls.

**Before installing** — Windows 11 x64 is required separately. This beta targets Steam Deck LCD. Replacing SteamOS or restoring it can erase local data. Back up and verify important files first. Session Deck does not install operating systems, drivers, firmware, DAWs or plug-ins. FM-1 requires a compatible, independently obtained runtime and firmware. The supported Native Mode tray is specific to Felucca 1.8.4 and engine 0.5.1.

[Download Beta 2](https://github.com/prestodaproducer-commits/session-deck/releases/download/v1.1.0-beta.2/Session-Deck-Beta-2.zip) · [SHA-256](https://github.com/prestodaproducer-commits/session-deck/releases/download/v1.1.0-beta.2/SHA256SUMS.txt) · [Source](https://github.com/prestodaproducer-commits/session-deck/tree/v1.1.0-beta.2) · [Report a bug](https://github.com/prestodaproducer-commits/session-deck/issues/new?template=bug_report.yml)

## Install and verify

1. Download **Session-Deck-Beta-2.zip** and **SHA256SUMS.txt** below. The automatically generated source archives are for developers.
2. In PowerShell, run `Get-FileHash .\Session-Deck-Beta-2.zip -Algorithm SHA256`. Compare all 64 characters. Extract All, open the extracted Session-Deck-Beta-2 folder, and verify `Get-FileHash .\Installer\Session-Deck-Beta-2-Setup.exe -Algorithm SHA256` against the installer line.
3. Read START-HERE.html. **Setup is unsigned.** Keep Windows security protections enabled. Stop on mismatches, an unexpected publisher, a security alert or a blocked installation. If verified, open setup and choose **Install Beta 2**. Keep it for repair or removal.

Beta 2 uses a separate folder and shortcuts. Save projects, finish recordings, back up Data and close Beta 1 before launching Beta 2. Setup leaves Beta 1 intact and does not migrate your library or preferences. Use copies of projects and re-add sample folders. To return, close Beta 2 and open the Beta 1 shortcut.

~~~text
A60143F2F963B648E6B2BD21A7CAD042C73BEA116AB4DF234F512E7887CE2BFA  Session-Deck-Beta-2.zip
ED7EBE28AC1BB6B24C1732A8CB41C34FFC5385A3D11FC600E02EDEF78837A30E  Installer/Session-Deck-Beta-2-Setup.exe
~~~

## What was tested

Automated tests covered first contact, a 200 ms hold, release, 12 repeat presses, overlapping fingers, chords, canceled touches and mouse capture loss. Sample Lab fixtures and isolated installation, repair, removal and rollback tests passed. No new physical input or live firmware audio tests were performed.

The installer is unsigned. Production certification remains on HOLD and the updater is disabled. Automated checks do not establish physical touch or audio performance. Hardware controls, docking, scaling, external interfaces, ASIO, MIDI, sustained recording, storage and third-party compatibility remain partially qualified. Historical Beta 1 results were 223/310 functional and 2/19 physical with 17 automated stages passed in scope. These are not new Beta 2 certification results.

[Install guide](https://prestodaproducer-commits.github.io/install.html) · [Manual](https://prestodaproducer-commits.github.io/manual.html) · [Known limits](https://prestodaproducer-commits.github.io/support.html) · [Previous Beta 1](https://github.com/prestodaproducer-commits/prestodaproducer-commits.github.io/releases/tag/session-deck-v1.1.0-beta.1) · [Community](https://github.com/prestodaproducer-commits/session-deck/discussions)

Eligible first-party code is [MIT licensed](https://github.com/prestodaproducer-commits/session-deck/blob/v1.1.0-beta.2/LICENSE). [Branding](https://github.com/prestodaproducer-commits/session-deck/blob/v1.1.0-beta.2/BRANDING.md) and [third-party notices](https://github.com/prestodaproducer-commits/session-deck/blob/v1.1.0-beta.2/THIRD_PARTY_NOTICES.md) are separate. Copyright © 2026 Black Eclipse Software LLC.
