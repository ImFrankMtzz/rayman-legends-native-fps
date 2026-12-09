# Release verification

- The Windows PowerShell installer applies each preset, switches between presets, and restores the original Ubisoft Connect executable by SHA-256. An unsupported executable is rejected before any files are written.
- The installed Rayman Control Panel 14.5 serializer read all three packaged deltas. Applying their writes to disposable copies of the supported executable produced the same SHA-256 as the standalone presets. The Mod Loader UI install/disable cycle still needs verification.
- The 120 FPS preset launched and showed both render phases while the game advanced at 60 ticks per second on the 180 Hz test system. The native 180 FPS preset is installed again. The 60 FPS preset was checked by executable hash.
- Tested against Ubisoft Connect executable SHA-256 C321765187A4143F6D923E40B162A3C55F279B215F41514360F7A84A8BD2AFA5. Steam, other builds, and Alt-Tab behavior on other configurations remain unverified.

## 0.3.0 in-game menu

- The in-game Options test showed the Frame Rate row clearing the Window control. Changing presets left the active rate at 144 until Accept applied the selected rate.
- On the 180 Hz primary display, requesting 540 scheduled 180 FPS at 60.0 simulation ticks per second. A steady 144 FPS run also held 60.0 simulation ticks per second. One earlier 144 FPS startup sample measured 11.7 ticks per second. The low sample did not reproduce on the repeat launch.
- RCP 14.5 deserialized the final executable delta and reconstructed the expected SHA-256. Full installation and removal of this exact ZIP through RCP remain untested.

## 0.3.1 Accept handling

- All four native Accept paths applied the new rate in an x86 emulation test of the patched executable, even with no settings file available. All four Cancel paths kept the applied rate.
- All 19 presets passed scheduler tests with display refresh inputs of 60, 75, 120, 144, 165, 180, 240, 360, and 540 Hz. The tests verify render scheduling over 60 simulation ticks. Physical display testing used the 180 Hz system.
- The 0.3.1 Options scene and all language entries match the 0.3.0 files that RCP 14.5 applied successfully on this installation.
- A live test with the installed Options assets switched from 180 FPS to 75 FPS and later to 175 FPS on Accept. At 175 FPS, the setting was saved and the simulation measured 60.0 ticks per second. The RCP-installed executable was restored afterward.
- An intermediate test build crashed on one startup. The final test build launched and completed the live Accept test.
