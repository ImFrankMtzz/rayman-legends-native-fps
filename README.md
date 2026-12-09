# Rayman Legends Native FPS

One Rayman Control Panel mod for the original 2013 PC game. Choose the FPS in Rayman’s Options menu and select Accept to apply and save it. Higher FPS modes schedule native frames between the 60 Hz simulation ticks and smooth camera motion, sprites, and the black swirl transition.

## Install

Download the RCP ZIP from the [1.0.0 release](https://github.com/kaanreal/rayman-legends-native-fps/releases/tag/v1.0.0).

1. Close Rayman Legends. Remove any older Native FPS preset in RCP, or restore the original executable if you used the standalone installer.
2. Check your clean Ubisoft Connect executable by running `Get-FileHash -LiteralPath '.\Rayman Legends.exe'` in PowerShell from the game folder. This mod supports SHA-256 `C321765187A4143F6D923E40B162A3C55F279B215F41514360F7A84A8BD2AFA5`.
3. In Rayman Control Panel, open Rayman Legends â†’ Mod Loader â†’ **Install from file**. Select the configurable ZIP and apply the changes.

## Choose your FPS

Open **Options** and use the **Frame Rate** arrows between **Resolution** and **Window**. Select **Accept** to apply and save your choice without restarting, or **Cancel** to keep the current rate. The mod also reads `%LOCALAPPDATA%\RaymanNativeFPS.ini` at startup. A missing file or invalid value uses 60 FPS.

Available FPS presets are 60, 75, 90, 100, 120, 144, 160, 165, 170, 175, 180, 200, 240, 280, 300, 360, 480, 500, and 540.

If the selected FPS is above the primary display’s active refresh rate, the game caps rendering at that refresh rate and shows the limit in Options. For even VSync pacing, match the preset to a supported Windows refresh mode. The patch uses fractional scheduling for rates such as 144 and 165 FPS to preserve the original gameplay timing. The patch uses borderless presentation and does not change Windows display settings.

## Restore

Disable the mod in RCP and apply changes. The config can stay in Local AppData for next time.

## Build from source

Install Python's `pefile` package and run the following from an x86 Visual Studio developer command prompt:

```cmd
ml /nologo /c /coff twirl.asm
python build.py "C:\path\to\clean\Rayman Legends.exe" "C:\path\to\Bundle_PC.ipk"
```

The build produces the RCP ZIP in `dist`. If RCP has already modified Options, you can pass the stock `menustart_options.isc.ckd` from its file history in place of the archive. It contains an executable delta and an updated Options scene built from the local game archive. Players supply their own copy of the game.
