# Session Deck Beta 1

**All-in-one production for on the go — DAWs, Standalone, VSTs, FM-1, and more!**

**Black Eclipse Software LLC · 1.1.0-beta.1 · Free proprietary beta · Steam Deck LCD running Windows 11 x64**

Start with a WAV and finish with a kit. Open Sample Lab from Session Deck’s Home screen, search your library, audition a section and send slices to pads. Save a snapshot, export your sounds and launch your installed DAW from the same app.

One installer includes Session Deck, Sample Lab and the offline manual. Bring your own audio. The screenshots use an empty library or synthetic examples. No samples are bundled. Read LICENSE.txt before installing.

## Install safely

Use only the official Beta 1 release page. Download **Session-Deck-Beta-1.zip** and **SHA256SUMS.txt**. In PowerShell, run `Get-FileHash -Algorithm SHA256 .\Session-Deck-Beta-1.zip` and compare the entire result with the published ZIP checksum. Extract All into a fresh folder. Open **START-HERE.html** and read Installation and Licensing and notices. From the extracted folder, run `Get-FileHash -Algorithm SHA256 .\Installer\Session-Deck-Beta-1-Setup.exe` and check the installer line too.

**Setup is unsigned.** Windows may show SmartScreen or an unknown publisher warning. Keep protections enabled. Stop if either hash differs, the source is uncertain, security software reports a threat or Windows blocks setup.

Use .NET Framework 4.8 or compatible 4.8.x, working Windows audio drivers, desktop shortcut support and writable user folders. Allow 10 MB for setup plus space for audio, projects and backups. Choose **Install Beta 1** and open **Session Deck Beta 1 (Public)** from Start. Keep the installer for repair and removal. Updates are manual.

## SHA-256

**Session-Deck-Beta-1.zip**

`43E9220D983F46A4BE35A7405A86B4FE96048D0F5F0066E3633F68D4C165BE21`

**Session-Deck-Beta-1-Setup.exe**

`AE40ECB451B6FE17EC6A6242C20A695244444C434E1B268CE972756803723234`

## Before you rely on it

All 17 automated stages passed within scope. Formal passes cover 223 of 310 functional requirements and 2 of 19 physical cases. This beta has no production certification. Rapid scrolling can lag. Back up projects and finish takes before disconnecting devices. Touch, physical keyboard and controller behavior, display scaling, docking, sleep, external interfaces, ASIO, MIDI, sustained recording and host compatibility still need broader verification. Interrupted takes can lose audio. Moving or renaming a sample changes the original file. Back up before moving projects or disconnecting storage. Read KnownIssues.md for additional limitations.

DAWs, plug-ins, instruments, FM-1 runtime and firmware require separate installation and applicable licenses. Native SteamOS is unsupported. Session Deck is independent of Valve, Microsoft, Ableton, Native Instruments and Akai. No endorsement is implied.

For help, email **blackeclipsesoftware@gmail.com** with the version, steps, expected result and what happened. Remove personal details and licensed content before sharing. See **Documentation/Guide.html** in the extracted folder for known issues, backup, recovery and feedback instructions.

Copyright © 2026 Black Eclipse Software LLC. All rights reserved.
