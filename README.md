# Houdini to Unreal Volume Pipeline

A simple Python bridge to export Pseudo-Volume Textures from Houdini and automatically set up the Media assets and Material Instance in Unreal Engine.

## How It Works

1. **Houdini:** Reads the selected `Labs Volume Texture Export` node, calculates `xy_frames` (square root of `slices`), and saves a `metadata.json` file next to the `.exr` sequence.
2. **Unreal Engine:** An Editor Utility Widget lets you pick the `metadata.json` file and runs a Python script that creates (or updates) all required assets:
   - `ImgMediaSource` (`imgSource_<asset_name>`)
   - `MediaPlayer` (`mediaPlayer_<asset_name>`, looping enabled)
   - `MediaTexture` (`mediaTexture_<asset_name>`)
   - `MaterialInstanceConstant` (`MI_<asset_name>`) with `RT` and `XYFrames` linked automatically.

## Prerequisites

- **Houdini** with **SideFX Labs** (`Labs Volume Texture Export`).
- **Unreal Engine** with these plugins enabled:
  - Python Editor Script Plugin
  - Volumetrics

## Setup

1. **Unreal Python Script**
   - Put the Unreal `.py` script (e.g., `volume_importer.py`) inside `<YourProject>/Content/Python/`.
   - Restart Unreal if you just created the `Python` folder.
   - Update the paths at the top of the script for your project (destination folder and Master Material path).

2. **Master Material**
   - Based on Unreal's **Volumetrics** plugin raymarching material.
   - Must expose two parameters with these exact names:
     - `RT` (Texture Parameter)
     - `XYFrames` (Vector Parameter)

3. **Editor Utility Widget**
   - Create an Editor Utility Widget with a `File Path` variable exposed via a `Single Property View` and a button calling `Execute Python Command`:
   - `import importlib, yourPythonFileName; importlib.reload(yourPythonFileName);yourPythonFileName.import_volume(r"{Path}")`

## Usage

**Houdini**
1. On `Labs Volume Texture Export`, set the output folder directly inside `<YourUnrealProject>/Content/Movies/<SimName>/` and render the `.exr` sequence.
2. Select the node and run the Houdini script (run `exec(open(r"path/to/script.py").read())` in `Windows -> Python Shell`) to generate `metadata.json`.

**Unreal Engine**
1. Right-click the Editor Utility Widget and select **Run Editor Utility Widget**.
2. Pick the generated `metadata.json` and click **Import**.
3. Re-importing the same `asset_name` updates the existing assets automatically.

## Limitations

- **Hardcoded Unreal paths:** The destination folder (`folder_path`) and Master Material path/name (`master_mat`) are hardcoded in the Unreal Python script and must be changed manually to match your project.
- **Square atlases only:** `xy_frames` assumes equal rows and columns (`sqrt(slices)`).
- **Absolute paths:** `metadata.json` stores the absolute export path, so render directly into Unreal's `Content/Movies/` folder to avoid broken links.
