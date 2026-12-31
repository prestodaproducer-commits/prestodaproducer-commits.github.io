# Session Deck — Temporary Beta Download Suspension

During additional installation testing on a clean Windows 11 environment, Microsoft Defender flagged the Session Deck launcher. We are investigating whether this is a false positive or an underlying security issue.

As a precaution, beta downloads have been temporarily suspended. Existing beta users should refrain from running affected versions until the investigation is complete.

Session Deck remains an open-source project, and development is continuing. Downloads will resume once the security issue has been resolved and verified.

Thank you for your patience and support.

— Black Eclipse Software LLC

[Code signing policy](https://github.com/prestodaproducer-commits/session-deck/blob/main/SIGNING.md)

---

# Session Deck 1.1.0-beta.4 · Discovery and optional migration

![Session Deck • Home, plug-in discovery, FM-1 setup and Sample Lab • Black Eclipse Software LLC](https://prestodaproducer-commits.github.io/assets/branding/session-deck-release.jpg)

Session Deck is a free, open-source, unified music production interface designed for Steam Deck running Windows 11.

**All-in-one production for on the go — DAWs, Standalone, VSTs, FM-1, and more!**

Launch independently installed DAWs and standalone instruments, browse Install Center, find VST2, VST3 and CLAP candidates for your host, set up FM-1 and make kits in Sample Lab. Arrange windows in Workspace and switch back from Windows with **Return to Session Deck**. Supply third-party software, runtime and firmware separately.

[See the screenshot gallery](https://prestodaproducer-commits.github.io/session-deck.html#screenshots) · [PDF manual](https://prestodaproducer-commits.github.io/Session-Deck-Manual.pdf)

**[Join the Session Deck Facebook group](https://www.facebook.com/groups/1400693771946377)** to share music, setups and tutorials, ask questions or suggest a workflow. Use [GitHub Discussions](https://github.com/prestodaproducer-commits/session-deck/discussions) for technical help, modding and development.

Black Eclipse Software LLC · Windows 11 x64 · .NET Framework 4.8 · unsigned public beta

[Download the ZIP](https://prestodaproducer-commits.github.io/install.html#suspension) · [SHA-256 file](https://prestodaproducer-commits.github.io/install.html#suspension) · [Source](https://github.com/prestodaproducer-commits/session-deck/tree/v1.1.0-beta.4) · [Previous release](https://github.com/prestodaproducer-commits/session-deck/releases/tag/v1.1.0-beta.3)

Optional first-run discovery finds supported music apps, plug-in candidates and verified FM-1 runtimes. Choose sample and firmware folders yourself. Import compatible settings, projects and the Library index from an earlier public beta with a recoverable backup.

- Refresh Install Center after installing vendor software. Check plug-in candidates in a compatible host. Detection never loads plug-ins.
- Sample Lab tracks changes in configured folders. Keep unavailable entries and reconnect the original volume. Refresh manually if necessary.
- FM-1 keeps single-press play and hold. Discovery checks compatible runtime files and screens .fwsc candidates. Supply your own authorized files. No firmware or runtime is included.
- Use **Return to Session Deck** across editions. Repair Beta 4 if earlier setup recreates an older shortcut.

## Upgrade

Save your work, back up Data and quit all editions. Beta 4 has its own folder and Start entry. On first launch choose a verified earlier public installation to import, or skip to start fresh. Import replaces the active Beta 4 data set after retaining the previous destination in MigrationBackups. External audio stays in place. Use Start to return to a prior edition.

**Settings → Discovery & import** shows detected apps, instruments, plug-in candidates, libraries, storage, FM-1 and previous public installations. Choose Skip / open Home to bypass setup. To import later, choose Import on next start and restart normally. Import is optional and replaces the active destination as a whole. Keep independent backups.

[Discovery, migration and recovery guide](https://github.com/prestodaproducer-commits/session-deck/blob/v1.1.0-beta.4/docs/DISCOVERY.md) · [Manual](https://prestodaproducer-commits.github.io/manual.html) · [Changelog](https://github.com/prestodaproducer-commits/session-deck/blob/v1.1.0-beta.4/CHANGELOG.md)

## SHA-256

```text
FAEFDD4EBA170411507F86C9338C85812E6D69C910131332F8A4E8F5FEAC9B48  Session-Deck-Beta-4.zip
5727ADCA6EF1312816A3B0B5087CC8B977A04D75FF1C91FFBA1EC65F0E244588  Installer/Session-Deck-Beta-4-Setup.exe
```

## Known issues and beta limitations

> The installer is unsigned. Production certification remains on HOLD and the updater is disabled. Automated checks do not establish physical touch or audio performance. Hardware controls, docking, scaling, external interfaces, ASIO, MIDI, sustained recording, storage and third-party compatibility remain partially qualified.

- **Historical Beta 1 qualification** • 223 of 310 functional requirements and 2 of 19 physical cases have formal passes. The other 87 functional requirements and 17 physical cases remain partially verified or blocked. All 17 automated stages passed within their tested scope. This beta has no production certification. Keep backups before working on important projects.
- **Input and display** • Touch, controller repeat, docking, sleep and Windows scaling need broader evidence. Compact rails scroll. The touch keyboard can obscure fields. Desktop icons may overlap a centered logo.
- **Observed performance** • Some rapid scrolling frames ran late in software tests.
- **Storage** • Removable-drive changes, very long paths and Explorer responsiveness can vary. Indexing takes time. A confirmed move or rename affects real files.
- **Audio** • External interfaces, ASIO configurations, exclusive modes, sustained playback, MIDI disconnects, monitoring, capture and latency remain device-dependent. Interrupted takes may lose audio.
- **External tools** • Catalog entries may be outdated. A fresh install has no vendor tools, queue worker, dedicated Carla package, FM-1 runtime or firmware. Publisher links, host import, drag-and-drop, session recall and emulator workflows depend on separate software. Slice ordering and MIDI exchange are available. This release makes no claim of a standalone multitrack sequencer.
- **Discovery and migration** • Detection is best effort. Missing drives and unsupported versions need manual attention. Import only compatible official data. Keep your backups and check project references. Legacy installers can recreate versioned return shortcuts. Repair Beta 4 to consolidate them.
- **Installation** • The package is unsigned. Older system-wide tools can supply the catalogs in preference to the local copies. Use one Beta 4 instance at a time. Sign-in text refers to systems with an earlier installation. Technical folder names may retain older identifiers.
- **Updates and rollback** • Production updating is on hold. Reinstall manually. Removal keeps data, changes made in external programs and any manually selected wallpaper.
