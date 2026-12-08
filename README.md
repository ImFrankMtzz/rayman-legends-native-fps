# Rayman Legends Native FPS

Native 60, 120, or 180 FPS rendering for the original 2013 PC game, with gameplay updated at 60 Hz. The higher presets draw the scene multiple times per simulation tick and interpolate render data for camera movement, sprites, and the black swirl transition.

## Compatibility

This release supports the Ubisoft Connect build with the following clean executable SHA-256.

```text
C321765187A4143F6D923E40B162A3C55F279B215F41514360F7A84A8BD2AFA5
```

Other executable builds, including Steam, need separate validation. The render presets use whole multiples of 60 Hz. Choose a preset at or below your display refresh rate. For the most even VSync cadence, match the preset to a supported refresh mode in Windows. On a 144 Hz or 165 Hz display, use the 120 FPS preset and a 120 Hz display mode if available.

The patch retains the borderless/windowed presentation path at every preset. It does not change Windows display settings, GPU driver settings, or saves. The original 180 FPS setup used a 180 Hz desktop and VSync. Alt-Tab behavior can vary and is still being tested.

## Install, switch, or restore

Close Rayman and extract the standalone ZIP. From a PowerShell window in the extracted folder, run:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install.ps1
```

The installer looks up the Ubisoft Connect game path and prompts for `60`, `120`, `180`, `Restore`, or `Status`. If needed, pass `-GameDirectory "D:\Games\Rayman Legends"` and `-Mode 120` to the same command. If the game folder requires administrator write access, run PowerShell as administrator.

The installer verifies the executable before writing, keeps a verified original backup beside it, and checks the result before replacing the game executable. Select `Restore` to return to the original game executable. Use only one executable patch at a time.

## Build from source

Use Python with `pefile` installed and run these commands from an x86 Visual Studio developer command prompt.

```cmd
ml /nologo /c /coff twirl.asm
python build.py "C:\path\to\clean\Rayman Legends.exe"
```

The build generates the standalone patch manifest and Rayman Control Panel test packages. The release includes patch data only. Players supply their own copy of the game.
