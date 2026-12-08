# Release verification

- The Windows PowerShell installer applies each preset, switches between presets, and restores the original Ubisoft Connect executable by SHA-256. An unsupported executable is rejected before any files are written.
- The installed Rayman Control Panel 14.5 serializer read all three packaged deltas. Applying their writes to disposable copies of the supported executable produced the same SHA-256 as the standalone presets. The Mod Loader UI install/disable cycle still needs verification.
- The 120 FPS preset launched and showed both render phases while the game advanced at 60 ticks per second on the 180 Hz test system. The native 180 FPS preset is installed again. The 60 FPS preset was checked by executable hash.
- Tested against Ubisoft Connect executable SHA-256 C321765187A4143F6D923E40B162A3C55F279B215F41514360F7A84A8BD2AFA5. Steam, other builds, and Alt-Tab behavior on other configurations remain unverified.
