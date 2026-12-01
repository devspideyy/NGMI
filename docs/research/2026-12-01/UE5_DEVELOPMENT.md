# From research to an Unreal vertical slice

**Proposal, checked 1 December 2026.** This is the concrete next build sequence for NGMI's existing L3 milestone. It complements the [previous systems/backlog](../2026-11-27/UE5.md), [art bible](ART_ATMOSPHERE.md), [asset decisions](ASSET_DECISIONS.md) and [audio plan](AUDIO_MUSIC.md). No Unreal executable or editor is available in this workspace, and the repository contains no UE project. Code planning checks are recorded separately from engine acceptance.

## 1. Engine and scope

Use the same stable installed engine patch on both developers' machines. Epic's [5.8.4 announcement](https://forums.unrealengine.com/t/5-8-4-hotfix-released/2842775) verifies that release. The [5.9 announcement](https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840) still identifies Preview 2 and recommends testing previews on a copy. The [5.9 release-note page](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes) also says Preview. Therefore **5.8.4 is this pass's verified candidate, not a promise that it will remain the latest patch**. Check Launcher when the project is created, record the chosen patch, and change it only through a small import/package regression test. A bug tracker target fix is not proof that a patch has shipped.

Create `Game/NGMI.uproject` from the First Person Blueprint template. Package the unchanged template to Windows before adding assets. Record engine patch, CPU, GPU, driver, RAM, resolution and preset. The old GTX 1660/RX 5600-class 1080p/60 suggestion remains unmeasured. Frame time, memory and image readability must determine the eventual target.

Do the authored solo slice first: move, inspect, cross one taught trap, rescue Clavicoolar, gain Bone Smash, understand the headshot-only effect, survive the staged squad gag, then exit. It should prove a coherent 12-15-minute first play before the full L3 chapter grows to the proposed 23 minutes. Co-op, procedural rearrangement, clip capture, chat integrations and a complete roster do not help validate this first loop.

## 2. An actual layout starting point

![Authored L3 spatial study](L3_BLOCKOUT.svg)

The [editor starter](../../../tools/ue5/README.md) contains source code and an editable layout. Its plan has an elevated entry overlooking a ground-floor press hall, a control/rescue side bay, a service return loop, a practice pocket, an arena and an elevated exit catwalk. Ten floor/platform pieces are connected by two 3 m stairs. The route drawing comes from the same data used for placement.

The **131 generated actor records** are 107 geometry boxes, seven preview lights, 16 event markers and a PlayerStart. These are prototype dimensions, not measurements of imported props. The 16 markers identify scene responsibilities; they have no event logic. All intended gates are open. The control/rescue divisions are low rails so the entry sightline can be studied before adding final glazing and mesh detail. The cage proxy hangs above the furnace as in SCRIPT 3.2; its safe landing marker is a future interaction location. Geometry planning tests check that the raised exit has support below its doorway and that the last stair tread reaches the landing with one normal riser. Only Unreal can establish usable collision, navigation and camera comfort.

Run the dry planner now; run `--apply` inside the new Unreal project when ready. The editor adapter checks dirty packages, the asset registry and destination package files before creating a new versioned prototype map. It does not update a shared map, acquire assets or edit settings. A new map can remain partially generated after an engine-side failure; inspect it before retrying under another name. The starter intentionally uses editor Python only for construction. Gameplay belongs in Blueprints: Epic states Python is editor-only, including no gameplay execution in PIE or cooked builds. [Editor Python documentation](https://dev.epicgames.com/documentation/unreal-engine/scripting-the-unreal-editor-using-python).

## 3. First import batch: preserve the game's identity

Use the original prop branch as the source of these meshes, after it is adopted by the team. Do not assume paths in that branch are installed on main. The [prop manifest](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/art/props/PROP_LIST.csv) and [import notes](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/art/props/README.md) are the source records.

| Batch | Source objects | First inspection | Replace prototype only when |
|---|---|---|---|
| Architecture test | `SM_Catwalk_400`, straight/elbow/valve pipes | 4 m intended snap pitch, actual bounds, collision, UVs | Repeated pieces align without edge catches or missing rail collision |
| Press | `SM_BonkPress_Frame`, `SM_BonkPress_Ram` | Preserve their shared assembly coordinates; movable ram separate | Ram traverses full range without clipping frame or trapping a player outside the intended hazard |
| Rescue | `SM_HangingCage`, `SM_Furnace` | Cage opening/door separation, silhouette, material slots | Character can approach/rescue without intersecting collider; furnace silhouette stays distinct |
| Gag | `SM_BonkHammer`, `SM_PracticeHelmet` | Hand attachment, scale, readable contact point | Timing reads from first-person camera and remains cartoon slapstick |
| Clinic identity | `SM_RingLight`, `SM_DaysSinceSign` | Emissive surface vs real light, readable typography | The sign and ring are legible without bloom or color vision |

Import one representative object first into a disposable test map. Verify centimetres, forward/up axes, pivot, dimensions, material-slot count and collision before batch importing. The prop README's general "Combine Meshes" setting is not a substitute for checking moving parts. Never combine the ram with its frame or merge a future moving door into a static cage assembly. Do not enable Nanite on every asset by habit; assess the asset type and the project's rendering path.

The earlier five-GLB sample found UV0/normals but no textures, skins or animations. Procedural wear shown in generator thumbnails was not automatically present in those exports. Those findings are a limited sample, not a complete FBX validation. Plan to build materials and rig or split original characters; a static mesh named after a monster is not an animation-ready enemy.

## 4. Build a material kit before dressing eight floors

Start with the four existing PBR candidates: Painted Concrete 02, Concrete Floor Damaged 01, Rusty Metal 03 and Metal Grate Rusty. The new asset register adds alternatives for specific gaps. Keep the test room under neutral lighting before applying the clinic palette. Decide a common surface scale against a 1 m ruler and a human reference, then check the same scale in a near wall, floor and repeated catwalk.

| Proposed material | Inputs and parameters | First proof |
|---|---|---|
| `M_NGMI_Surface` | Base color, normal, roughness, optional metal/AO; tile scale, tint, roughness range | A concrete wall and painted steel prop remain distinct under white, green and orange lights |
| `M_NGMI_PaintedMetal` | Paint and exposed substrate, authored wear mask, restrained edge variation | Wear follows hand contact, moving parts and water flow; no random all-over rust |
| `M_NGMI_Emissive` | Linear color and controlled emissive strength | Ring/sign retains shape without clipping; separate light provides useful illumination |
| `M_NGMI_Glass` | Limited material family for jars/booths; explicit roughness/opacity | Correct depth sorting and readable important contents at every supported preset |
| `M_NGMI_Sign` | Original editable type/art plus paper/metal substrate | Clue can be read at intended distance with glare and motion disabled |

Use color textures as color data and masks/roughness as linear data. Inspect normal orientation against a raised/indented feature; an OpenGL normal may need its green channel inverted for the chosen UE import convention. Flip once, then record the import preset. Do not indiscriminately repack or resample textures until visual checks establish which channels are actually provided.

Begin with 2K surfaces and shared material instances; raise resolution only for a named close-up that fails. Repeating architecture benefits from reusable trim and tile families. Hero character skin, props and the Before Photo need a consistent original design language, not an arbitrary mix of stock human faces. Keep opaque structure, decals, glass and VFX costs visible during profiling. Nanite does not remove material, transparency, lighting or collision costs. [Nanite overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine).

## 5. Establish the look with a repeatable review room

Set up three fixed review positions: the entry/cage vista, the press warning pocket and the first squad-cover position. Record camera height/FOV and use the same positions for changes. These are review cameras, never a reason to seize player camera control. Use the art guide's shot list for the rest of the campaign.

First make floor edges, doorway depth, the cage and the control surface readable using neutral materials and modest lights. Then introduce furnace orange and green practicals. Set and record exposure before grading. Add wear, fog, grain, bloom and vignette only after the route reads. The numerical values in the browser preview are not physical UE calibration. The starter's lights are also temporary composition aids.

Give ring lights a small emissive visual surface plus a controlled light source. Epic warns that very small bright emissive surfaces can create Lumen noise. Test a moving flashlight in fog: temporal reprojection can leave trails, so a fast-moving light may need reduced or zero volumetric scattering contribution. [Emissive guidance](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-emissive-material-input-in-unreal-engine), [volumetric fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine).

Test the lowest supported GI/reflection setting separately. Current Lumen scalability is version-dependent; do not carry forward a blanket claim that every Medium setting disables every Lumen feature. Read the guide for the pinned engine. Whatever renderer is selected, the press warning, rescue interaction and sniper tell need direct geometry/UI/audio cues. A decorative mirror reflection cannot be the only warning. [Lumen performance guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-performance-guide-for-unreal-engine).

## 6. Blueprint contracts that turn the study into play

These are proposed integration contracts, not generated Blueprints. Keep the existing script/character IDs when connecting dialogue or saves. The stable state IDs below belong to the prototype; reconcile them with the team's final chapter schema before migration.

| Responsibility | Authoritative state and event | Consequence / retry requirement |
|---|---|---|
| Press controller | `warning -> active -> recovery`; `press_shutdown` | Visual timing, collision and sound use one phase; a load restores a safe phase before player control |
| Control switch | `l3.control_used` | Set once; stop press and enable rescue atomically; repeated interaction cannot regrant progress |
| Rescue | `l3.clavicoolar_rescued` | Complete interaction, grant Bone Smash once, save the gift and open the return route |
| Practice | `l3.bone_smash_practiced` | Teach activation and the damage category in a safe pocket; assist input does not withhold progression |
| Squad | `inactive -> warning -> firing -> surrender -> resolved` | Stage four stations; boss progress is independent of cosmetic slow motion and punchline playback |
| Bone Smash | Owned/active/remaining/cooldown; damage category `Headshot` | 20 s headshot immunity from current design; body/environment damage still follows their rules |
| Audio director | State requests + high-priority warning/dialogue events | Route cue IDs from the audio matrix; UI music volume does not mute gameplay warnings |
| Exit | `l3.squad_resolved` plus checkpoint | Allow chapter transition exactly once; package the target map and its dependencies |

Use one event source per state change. The press Blueprint should drive both animation and warning, rather than a sound looping independently of the moving ram. Keep damage/rating changes in the owning player component. Save stable IDs and values, not live actor references. Emit explicit AI noise events when the design requires hearing; playing a sound alone is not the same gameplay signal. [Blueprint practices](https://dev.epicgames.com/documentation/unreal-engine/blueprint-best-practices-in-unreal-engine), [saving/loading](https://dev.epicgames.com/documentation/en-us/unreal-engine/saving-and-loading-your-game-in-unreal-engine), [AI Perception](https://dev.epicgames.com/documentation/en-us/unreal-engine/ai-perception-in-unreal-engine).

Do not expand Bone Smash to all-damage invulnerability. Keep Before Form as six-second invisibility with attacks disabled and unchanged capsule size when later floors are built. Keep the Touch Grass ultimate distinct from the early-exit ending. These consistency points prevent a visually appealing prototype from quietly changing the campaign's mechanics.

## 7. Ordered acceptance gates

| Gate | Concrete output | Evidence needed before expanding |
|---|---|---|
| G0 Environment | Same stable patch, packaged First Person template | Both machines open/run it; hardware and patch recorded |
| G1 Spatial study | Generated prototype map, then edited greybox | Walk start-to-exit with keyboard/controller; inspect falls, stairs, door openings, camera and sightlines |
| G2 Readable trap | One complete press cycle, control and safe refuge | New player predicts hazard; warning survives low settings, mono audio and reduced effects |
| G3 Persistence | Rescue, gift, shortcut and checkpoint | Reload before/during/after rescue and active power; no duplicate gift or locked route |
| G4 Signature encounter | Practice, four staged squad positions, surrender and exit | Player understands headshot-only rule; PING/punchline timing does not hide the next warning |
| G5 Look and sound | One final-quality room plus adjacent transition | Neutral/material comparisons, primary art shots, dialogue/cue priority and loop transition recording |
| G6 Packaged slice | 12-15-minute target, original temporary rigs/VO | 3-5 first-time tests; actual timing, confusion/retries, target-machine frame-time/memory capture |

For G6, record the press, rescue and squad independently; do not stretch the level to hit a stopwatch. Expand a decision or teach a rule where play is thin. Remove repetition where play drags. A single beautiful screenshot does not satisfy G2-G4, and engine FPS from an empty room does not satisfy G6.

## 8. What to do after the slice

Promote the proven interaction, cue, checkpoint, rating and power contracts into reusable components. Block all eight chapter routes using the existing 180-minute proposal, then measure real first-play timings. Build four architectural families (clinic, service infrastructure, garden and theatre) with shared trim/signage/material history. Use the art and audio registers to commission or acquire only the gaps exposed by those routes.

L2 validates sound stealth, L4 the shared observation/rhythm system, L5 escort/emotional pacing, L6 controlled movement/flood states, L7 reuse of rhythm and stage direction, and L8 reliable mirror/ability convergence. Keep chapter-specific extravagance behind a reusable foundation. The next decisive deliverable is a packaged L3 experience with the gag working, not a larger unsorted asset folder.
