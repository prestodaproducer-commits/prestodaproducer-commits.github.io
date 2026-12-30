# O · Build the community edition

![Session Deck • Home, plug-in discovery, FM-1 setup and Sample Lab • Black Eclipse Software LLC](https://prestodaproducer-commits.github.io/assets/branding/session-deck-readme.jpg)

**[Join the Session Deck Facebook group](https://www.facebook.com/groups/1400693771946377)** to share music, setups and tutorials, ask questions or suggest a workflow. Use [GitHub Discussions](https://github.com/prestodaproducer-commits/session-deck/discussions) for technical help, modding and development.

### What you are building

Session Deck 1.1.0-beta.4 uses C# and Windows Forms on .NET Framework 4.8, with Windows SQLite, Windows APIs and integrated Sample Lab. The source edition produces a working unofficial x64 launcher and a separate per-user installer. The preserved official download uses its original icon, name and help files. Do not use this build to repair an official installation.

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

The snapshot starts from tag v1.1.0-beta.1, commit 937ad26260012aa4d4e13a477a2259a5cbdd3def. It includes the 67 launcher source units and derives setup from public packaging revision 2. Differences include neutral artwork, unofficial metadata and window identities, local catalog priority, separate installer locations and a community help pointer. Historical identifiers remain for compatibility. The original provisioning wizard, vendor packages, private fixtures, personal data, official artwork and development history are outside the release. No byte-identical reproduction is claimed.

## P · Modify the interface and Sample Lab

### Follow a launch from the first click

- **Launcher.cs** contains Program.Main and the partial Launcher form. Follow Navigate to see section dispatch and Lab routing. Home.cs, HomeCarousel.cs and HomeEditing.cs handle rows, focus, favorites and shortcuts. Sections.cs builds application pages and LaunchApp handles the selected tile.
- **Core.cs** defines Preferences and MusicApp. Core.Discover reads config/applications.json, looks for installed programs, merges supported catalog results and valid registered paths, then returns choices. A missing executable leaves an unavailable entry that can lead to Install Center. SoftwareCatalog.cs handles the separate software-catalog.json metadata and publisher links. No worker or third-party installer ships here.
- **Preferences** live under Data beside build. Fullscreen, ReduceMotion, PollMilliseconds, Vst2, Favorites, Applications, Libraries, LabBackend and PreviewVolume are examples. Prefer the UI to editing preferences.json. Exit before backing up or restoring that file. Never commit personal settings or raw library databases.

### Three verified edits

Use a separate branch and keep a clean copy for comparison. These three edits were built together and passed the fixture checks. The color and title were also read from the compiled assembly. No physical display testing is implied.

1. **Theme.** In src/ConsoleDesign.cs find Theme.Amber and change Color.FromArgb(237,96,0) to Color.FromArgb(0,125,140). Rebuild and check the accent. Review contrast against Canvas and Surface and inspect focused controls. Cyan and Blue also supply text colors.
2. **Title.** In src/BuildIdentity.cs change the Name constant from Session Deck Beta 4 (Unofficial) to Studio Test (Unofficial). Rebuild to change the main window and tray label. For a distributed fork also customize the assembly title, product and About heading there. Keep the version and authorship accurate.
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

Run both commands in O. Follow the [community packaging guide](https://github.com/prestodaproducer-commits/session-deck/blob/main/BUILD.md) to generate the ZIP and checksums. Check the diff, remove personal paths and use original test material. Submit a focused patch through the contribution route, with reproduction steps and test scope. MIT permits commercial and noncommercial forks, closed modifications and redistributed builds. Include the copyright and MIT permission notice with copies or substantial portions. Retain all applicable third-party notices. Keep official artwork separate and identify the independent publisher. Ship only intended outputs, never the entire working folder or caches.

To return, save projects separately and exit the mod. If installed, remove it with its matching unofficial setup. Preserve its Data directory. Open the official edition from Start or reinstall using F. Restore only a verified, compatible official backup as described in J. Avoid overwriting official settings with fork data.

## Discovery and migration development

The partial Core in src/Discovery.cs combines catalog entries with Windows installation evidence. Keep the scan local, shallow and bounded. Plug-in architecture comes from PE headers. Never load a plug-in in the scanner. DiscoveryPage.cs combines results and exposes folder controls. LibraryUpdates.cs uses debounced local notifications as hints for the existing SQLite scanner. Keep Volume + Relative identity separate from the displayed path.

Migration.cs runs before the launcher or its database services open. It accepts supported earlier official public markers with data, verifies installed version metadata, prevents concurrent source launches, stages a separate snapshot and validates the database contract, projects and preferences. Backups use the same parent volume as Data. Never reuse an official marker or enumerate arbitrary forks automatically. When changing schemas, test old, new, corrupt and interrupted states before enabling import. Keep user paths, firmware, inventories, migration records, samples and profiles out of source control.

Run tests/Smoke.ps1 in a clean checkout. DiscoveryTests.cs uses temporary folders, synthetic registry values, a local Start shortcut fixture, PE samples, a mock runtime digest, synthetic .fwsc headers and disposable SQLite databases. It exercises migration, rollback, a failed commit and interrupted-start recovery. The fixture does not certify hardware or real firmware execution.
