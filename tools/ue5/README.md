# L3 editor starter

This tool creates an **open-roof greybox study** from [l3_blockout.json](l3_blockout.json). It is a source-code prototype for Unreal Editor, not a shipped UE project or gameplay implementation. See the [production guide](../../docs/research/2026-12-01/UE5_DEVELOPMENT.md) and [matching floor plan](../../docs/research/2026-12-01/L3_BLOCKOUT.svg).

## What is implemented

The standard-library Python planner validates the layout and produces a deterministic list of actors. The included layout contains 10 floor/platform pieces, 33 wall runs, two stairs, simple prop proxies, seven preview lights, 16 named event markers and one PlayerStart. Wall openings compile into separate side, lintel and sill boxes. The current plan generates **131 actors: 107 boxes, seven lights, 16 markers and one start**. Coordinates are in metres in JSON and become centimetres in Unreal. Cube scale is derived from the loaded engine cube's bounds.

The explicit editor path checks both the asset registry and physical `.umap`/`.uasset` paths, then creates a **new** map under `/Game/NGMI/Levels/Prototypes/`, then adds engine primitives, PointLights, TargetPoints and a PlayerStart. Labels and Outliner folders keep the result editable. It imports no external assets, changes no project settings and contains no automatic startup hook. Repeating generation requires a fresh map name; existing maps are refused. A partially created new map can remain if Unreal fails during generation; inspect it and choose a different version name before retrying.

## 1. Inspect without Unreal

From the repository root, with Python 3.10 or newer:

```bash
python tools/ue5/build_l3_blockout.py
python tools/ue5/build_l3_blockout.py --plan-out /tmp/ngmi_l3_plan.json --svg-out /tmp/ngmi_l3_plan.svg
```

On Windows use `py` if that is how Python is installed, and choose output paths such as `C:/Temp/ngmi_l3_plan.json`. With no `--apply`, the script does not import `unreal` or write any files unless output paths are provided. Do not point an output argument at an existing file you want to retain.

The drawing cuts walls at walking height, omitting overhead lintels and the supporting wall below the elevated exit. Overhead cage/press proxies are outlined. It shows authored geometry and route intentions, not measured visibility or character collision. Blueprints must eventually enforce the control/rescue/ability/arena gates; every opening is passable now.

## 2. Create the Unreal project

Use the agreed stable UE patch and the First Person Blueprint template at `Game/NGMI.uproject`, following the repository README. First package the unchanged template to Windows. Record the exact patch, PC and result. The tool targets documented UE 5.8 editor APIs, but **has not been run in Unreal here**. UE 5.8.4 remains the verified stable candidate in this research; 5.9 was still labeled Preview 2 on 1 December.

Enable **Python Editor Script Plugin** in Edit > Plugins, then restart. The starter uses native editor subsystems, Asset Registry and Paths APIs. Save the template map and all modified assets, and stop Play In Editor. The script refuses generation while PIE is running or any existing map/content package is dirty. This guard matters because the documented 5.8 `new_level` operation closes the current map without saving it.

## 3. Run explicitly in Unreal Editor

Open the Output Log and select its Python command input. Replace the local path below with your checkout path. Run these lines:

```python
import sys
sys.path.insert(0, r"C:\work\NGMI\tools\ue5")
import build_l3_blockout as l3
l3.main(["--apply", "--level-path", "/Game/NGMI/Levels/Prototypes/L_L3_Study_01"])
```

After editing the script in the same editor session, use `import importlib; importlib.reload(l3)` before running it again with a new map name. `L_L3_Study_02` is a suitable second iteration. No command-line editor automation, custom plugin, paid asset or API key is required.

Use the World Outliner folders `NGMI_Blockout/Floors`, `Walls`, `Stairs`, `Placeholders`, `PreviewLights`, `EventMarkers` and `Entry` to inspect the result. Apply your project's First Person GameMode through World Settings if it is not inherited. Test the PlayerStart, both stairs, low rails and all doors in Play In Editor. These steps remain required before calling the result traversable. Re-run once with the same saved prototype name and confirm it is refused without changing the map; this is a required first engine check of the preflight guard.

## 4. What the study does not do

The press does not move or hurt the player. The cage proxy hangs above the furnace, matching the script; its lowering/landing and lock are not implemented. There are no enemies, abilities, triggers, navigation mesh, objective UI, dialogue, save slots, sound or chapter transitions. TargetPoints are design markers, not volumes or executable events. Proxy boxes are not the original prop meshes. The roof is intentionally omitted to inspect layout; final lighting requires a ceiling, sealed walls, correct exposure, material instances and the chosen renderer.

The seven movable point lights are uncalibrated composition aids. Their numerical values are not a Three.js-to-Unreal conversion, exposure recommendation or performance budget. Replace them with the art guide's controlled practical/furnace setup after neutral material tests. Check the scene at the team's lowest supported settings as well as the target preset.

No geometry or text claims 12-15 minutes of playtime. The prototype provides an arrangement to test; encounters, decisions, navigation and pacing create duration.

## Verification performed here

```bash
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tools/ue5 -p 'test_*.py' -v
```

Twelve standard-Python tests cover deterministic planning, unique IDs, finite positive dimensions, valid/nonoverlapping openings, stair rise/landing placement, support below the raised exit, prototype-only destination paths, a single authored beacon sightline, saved execution-result metadata, and refusal to proceed with existing registered packages, existing unregistered map files, unsaved work, initial asset discovery or PIE. The preflight tests substitute a tiny fake `unreal` module; they do **not** validate engine API bindings or rendering. The generated SVG was rendered and visually inspected. Unreal execution, import, navigation, collision, packaging and performance are pending.

## Official API references

Checked 1 December 2026:

- [Editor Python setup and editor-only scope](https://dev.epicgames.com/documentation/unreal-engine/scripting-the-unreal-editor-using-python)
- [LevelEditorSubsystem: new_level, is_in_play_in_editor, save_current_level](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/LevelEditorSubsystem)
- [EditorActorSubsystem: spawn_actor_from_object and spawn_actor_from_class](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/EditorActorSubsystem?application_version=5.8)
- [EditorLoadingAndSavingUtils: dirty map/content packages](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/EditorLoadingAndSavingUtils)
- [Asset Registry](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/AssetRegistry?application_version=5.8) and [Paths](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/Paths): package/file existence checks
- [PointLightComponent](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/PointLightComponent)
- [5.8.4 release announcement](https://forums.unrealengine.com/t/5-8-4-hotfix-released/2842775)
- [5.9 Preview 2 announcement](https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840)
