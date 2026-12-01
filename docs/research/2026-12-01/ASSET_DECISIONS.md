# NGMI — Incremental Asset Decisions

**Research date: 1 December 2026. Status: proposals for review.**

The next useful acquisition work is a small architecture, surface-detail and motion pass around **L3: Bone Smash Basement**. Keep the original furnace, press, cage, pipes, catwalk, safe-room ring light and signature gag. Establish a dependable import/material/rig pipeline before expanding the shopping list.

This pass adds **16 new candidates, A50–A65**, to the [49-row earlier register](../2026-11-27/ASSETS.csv). Eleven are explicitly listed as free, four have no observable current price, and one displays a US$13.99 Starter price. A displayed price is not an acquisition record. Nothing in this pass has been downloaded, purchased, imported or performance-tested. All uses, priorities and selection decisions below are research proposals.

The working campaign target remains the user's three-hour request. This document does not amend the owner's locked decisions or add floors, enemies, powers or story beats. The architecture and material suggestions support the existing eight-floor clinic.

## 1. Evidence and the gaps that matter

The source review used the prop-pack branch at immutable commit [16b37cb74df664ba6950c3f612684579785674ca](https://github.com/devspideyy/NGMI/tree/16b37cb74df664ba6950c3f612684579785674ca), particularly its [asset decisions](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/ASSETS.md), [art direction](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/ART_DIRECTION.md), [floors](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/LEVELS.md) and [79-row prop manifest](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/art/props/PROP_LIST.csv). Headgear is separately documented in the previous research. This pass rechecked text and publisher pages; prior contact-sheet and five-GLB audit findings remain separate evidence, with no new visual or UE validation claimed here.

| Production need | Existing material to preserve | Useful incremental work |
| --- | --- | --- |
| L3 architecture | Original catwalk, pipes, press, furnace and cage | Walls, corners, door openings, ceilings and a safe stair/landing solution fitted to the playable blockout |
| Clinic surfaces | Earlier rust, concrete, paint and tile candidates | One consistent master-material family plus sparse grime/leak decals |
| Practical lighting | FluorescentLight, RingLight, OperatingLamp, StageSpotlight | Light actors, exposure control and a few repeatable distribution profiles |
| Humanoid movement | Original character identities; prior C01–C03 routes | One actual skeletal target, a retarget proof and a small tested movement/reaction vocabulary |
| L5 rooftop graveyard | Six original tombstones, braces fence, Before Photo proxy, prior Dead Tree | Ground contact, leaf litter, a few background tree silhouettes and a controlled sky |
| Backgrounds | Existing H01–H06 candidates | Specific far-view cards or a sky-only panorama when a named shot needs one |

The existing static mannequin is not made skeletal by purchasing animations. Epic's [IK Rig documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine) starts from skeletal meshes and defined rig chains. Similarly, a fixture mesh and an emissive material still need an authored lighting setup. These integration tasks are more valuable than collecting another general prop bundle.

## 2. Minimal route for the first L3 slice

### Build first

Construct the playable boiler-room route from a small original architectural kit. Keep the nominal 4 m catwalk pitch separate from its 4.04 m outer mesh bounds; trim or rail overhang must not silently become the placement increment. Fit doorways, press lanes, rescue space, stairs and sightlines to the chosen player capsule and camera. Use the existing prop geometry as the recognizable identity of the room, subject to its documented collision, pivot and material work.

Start with four surface roles from the previous register: concrete floor, painted wall, rusty metal and metal grate. Bring them to a consistent apparent scale and roughness under neutral lighting before applying the green/orange treatment. Additional texture sets should solve a visible repetition or storytelling problem.

Choose one common humanoid retarget route for the first ghoul, the rescue NPC and the squad's short gag performance where practical. Author the exact resignation and “TOO MUCH BONE” timing around the scene. Fifty unrelated reaction clips cannot substitute for that authored payoff.

### Audition only three new free packages initially

| Candidate | Why it can earn its place | Small acceptance result |
| --- | --- | --- |
| **A50** Industrial Hall Shell | Provides structure absent from the hero-prop set | One corner, door and catwalk junction fit the measured room |
| **A56** Leaks and Decals | Adds local deterioration without another environment bundle | One leak and one grime decal work on the chosen wall material |
| **A57** IES profiles | Gives existing practical fixtures a repeatable beam shape | Two profiles read clearly at fixed exposure and acceptable shadow cost |

A50 is a shell audition. Its full prefabs have 8 m eaves and a pitched roof, so adopting an entire prefab would not establish a suitable clinic basement. Its publisher discloses Claude-assisted construction, with no text-to-image or text-to-model generation; the Fab AI flag is recorded in the JSON. Use only compatible pieces, or keep the original architecture route if conversion takes longer than building the missing pieces.

A56 and A57 also have integration work: a native Unreal decal material must be built for A56, and A57's light profiles must be attached to actual lights. Epic documents [decal projection and receiving materials](https://dev.epicgames.com/documentation/en-us/unreal-engine/decal-materials-in-unreal-engine) and [IES intensity and light types](https://dev.epicgames.com/documentation/unreal-engine/using-ies-light-profiles-in-unreal-engine?lang=en-US). Start with a small subset; the full catalog is not a scene-dressing target.

### Spend only against a demonstrated blocker

No new paid purchase is recommended for the blockout. If a reusable stair/structure solution remains the blocker after a small audition, compare **A51** with the time needed to finish the original kit. If A51 is selected later, use its included stairs, lights and decals before buying separate packs for the same roles.

For humanoids, use the previously researched C01–C03 route first. **A58** is a reaction supplement; **A59** is a conditional locomotion alternative; **A60** is a body/rig alternative. None is a complete enemy system. A59 is specifically on hold because the publisher's license pages need clarification for this two-person workflow.

The initial proposed new asset cash spend is therefore **zero**, excluding tools, hardware and labor. This is a production choice, not a claim that every shortlisted item is free or that acquisition terms have already been accepted.

## 3. New candidate register

“Free” below is the price shown on 1 December. “Unknown” means no current amount was exposed in the retrieved page. License codes are explained in Section 5. The [editable JSON register](data/asset_candidates.json) includes per-item overlap, evidence, import constraints, acceptance checks, free/build fallbacks and source links.

### Architecture

| ID / priority | Exact primary source | Listed evidence | Proposed decision |
| --- | --- | --- | --- |
| **A50 / P0** | [Modular Industrial Hall Shell — Spec3D](https://www.fab.com/listings/c27be6db-e2bf-4c18-85f8-c5351d9a9589) | **Free**; 54 pieces; 0.5 m grid; UE5.8 project plus interchange formats; three LODs and UCX collision claimed. **FAB_CONFIRM**. | Audition structural pieces for L3. Retain the original machinery and catwalk. The separately sold platform kit is not recommended here. |
| **A51 / P1** | [Old Factory Modular — 32cm](https://www.fab.com/listings/638bb326-a7ac-487b-b8e6-3769ca60dfed) | **Price unknown**; structural pieces, modular stairs, pendant fixtures and decals; Unreal format. Exact engine versions not exposed. **FAB_CONFIRM**. | Paid alternative if A50/original construction fails a named need. Potentially replaces separate E05/E12 surface-detail spending. |
| **A52 / P1** | [Hospital Modular Architecture — Gerard Estalella](https://www.fab.com/listings/95e9454f-cbc4-44b1-b39f-b3b1bf456d4e) | **Price unknown**; publisher states UE5.8.1, FBX, real-world scale and PBR/ORM materials. **FAB_CONFIRM**. | Compare later with E01/E02/E09 for one coherent clinical shell. Avoid accumulating multiple hospital kits with different proportions. |

A52's vintage architectural aesthetic is a candidate for L1/L4 and connecting service corridors. It is not the previously skipped Madd hospital. Mesh counts, module dimensions and collision details still need confirmation before it can be treated as a building kit for the game.

### Graveyard and organic surfaces

| ID / priority | Exact primary source | Listed evidence | Proposed decision |
| --- | --- | --- | --- |
| **A53 / P1** | [European Black Alder — Quixel Megascans](https://www.fab.com/listings/9de7ce19-5813-42d2-a5f0-5e6447006f72) | **Free**; 22 variants; seasonal/wind controls and LOD tiers. Unreal format. **FAB_CONFIRM**. | Try a few silhouettes around L5 and the approach. Terrain and extra scatter in the promotional scenes are explicitly not included. |
| **A54 / P2** | [Root Cluster 02 — Poly Haven, Jenelle van Heerden](https://polyhaven.com/a/root_cluster_02) | **Free, PH_CC0**; interchange formats; displayed 2.7 m width and approximately 340K triangles. | Optional close-view root detail. Keep the footprint small and deliberately choose reduced geometry or an appropriate rendering route. |
| **A55 / P1** | [Leaves Forest Ground — Poly Haven, Dario Barresi / Dimitrios Savva](https://polyhaven.com/a/leaves_forest_ground) | **Free, PH_CC0**; 1K–8K surface maps, packed ARM and both normal conventions. | Add organic ground variation between original graves. Begin with 2K and inspect scale/repetition from the actual camera. |

The rooftop remains a walled clinic garden. Sparse vegetation should reinforce that constructed space. It should not become a separate forest biome, a large terrain project or another enemy roster.

### Surface detail and practical lights

| ID / priority | Exact primary source | Listed evidence | Proposed decision |
| --- | --- | --- | --- |
| **A56 / P0** | [Leaks and Decals — matidfk](https://www.cgtrader.com/free-3d-models/textures/decal/leaks-and-decals) | **Free, CGT_RF_NO_AI**; 32 listed decal entries, including leaks, grime, mold and rust; 4K maps. | Try selected leak/grime textures before E05/E12. The included bullet-hole subset does not create a new decoration requirement. |
| **A57 / P0** | [IES Light Profile Pack — Construct Games](https://www.fab.com/listings/e0131df5-6fcd-42f4-86db-b406a3b4127d) | **Free**; 50 profiles and 18 light-function materials; Unreal format. **FAB_CONFIRM**. | Use a few profiles with the original clinic fixtures. Check the actual supported project version and material migration. |
| **A65 / P1** | [Industrial Wall Lamp — Poly Haven, Kuutti Siitonen](https://polyhaven.com/a/industrial_wall_lamp) | **Free, PH_CC0**; rusted caged fixture, 0.4 m tall, approximately 4K triangles; glass/emissive/PBR channels. | Optional service-wall silhouette for L2/L3/L6. Preserve the existing 400-triangle fluorescent fixture and story-specific RingLight. |

An IES profile describes a light distribution; it is not a mesh or a complete flicker/control system. A65 supplies a fixture, but its glass material and light actor still need to be built and checked in the project.

### Rigged bodies and motion

| ID / priority | Exact primary source | Listed evidence | Proposed decision |
| --- | --- | --- | --- |
| **A58 / P1** | [Horror Animation Pack — conusyntax](https://www.fab.com/listings/1de64ab3-29a6-4412-9543-b15bea666cf9) | **Price unknown**; 50 looping fear/reaction clips, animated fingers, Unreal/Unity/FBX. **FAB_CONFIRM**. | Supplement a demonstrated reaction gap after testing on the actual rig. Keep the signature gag authored to NGMI timing. |
| **A59 / P2** | [Zombie Starter — MoCap Online](https://mocaponline.com/collections/game-animations/products/zombie) | **US$13.99 displayed for STARTER**; 26 actions with root/in-place variants; UE4-skeleton delivery and FBX described. **MCO_HOLD**. | Conditional Sub-5 Ghoul motion option. No cart discount or final tax-inclusive quote was verified. License scope must be settled before purchase. |
| **A60 / P2** | [Patient — Dary Palasky](https://www.fab.com/listings/8072b37d-e29c-485f-92e9-20188abb5deb) | **Price unknown**; UE5 skeleton claimed, 52 face morphs, six expressions, cloth simulation and 58,685 triangles. **FAB_CONFIRM**. | Possible background-patient body if character construction blocks progress. Exact skeleton hierarchy, animation coverage and visual fit remain unverified. |

A60 is not a replacement for Kevin or a named host. Keep original fictional identities and review any purchased body for the clinic's tone. For paid items without an evaluation download, production acceptance tests remain pending until legitimate evaluation or licensed files exist; listing research cannot prove the rig works.

### Reference scenes

| ID / priority | Exact primary source | Listed evidence | Proposed decision |
| --- | --- | --- | --- |
| **A63 / P1** | [Derelict Corridor Megascans Sample — Quixel](https://www.fab.com/listings/d825ff9c-77da-45a4-9619-c989e6dfdda6) | **Free**, Unreal sample; creator warns about project size/loading time. **FAB_CONFIRM**. | Study layered deterioration, clutter hierarchy and atmospheric contrast in a separate project; reproduce one useful principle in L3. |
| **A64 / P0** | [Content Examples — Epic Games](https://www.fab.com/listings/4d251261-d98c-48e2-baee-8f4e47c67091) | **Free**, Unreal technical samples. **EPIC_SAMPLE_CONFIRM**. | Use the Decals, Animation Retargeting or FBX Import Options map for the current blocker. It complements prior C03 rather than becoming a game framework. |

Epic's [sample documentation](https://dev.epicgames.com/documentation/unreal-engine/content-examples-sample-project-for-unreal-engine?lang=en-US) explains that compatible engine versions affect sample availability. The web documentation's default version is not an instruction to upgrade NGMI. Record the version actually used for every audition.

## 4. Background JPEGs, HDRIs and art-card slots

Two new sources are useful because they fill specific composition needs. They are alternatives to the earlier H01–H06 rows; no new image was downloaded or modified in this pass.

| ID | Original asset and creator | Source download offered | Intended slot and acceptance |
| --- | --- | --- | --- |
| **A61** | [Industrial Pipe & Valve 01](https://polyhaven.com/a/industrial_pipe_and_valve_01), Philip Modin | Free CC0 HDR/EXR up to 16K; original **8K tonemapped JPG**, displayed at 6.24 MB | A tightly constrained view into an inaccessible L3 service bay, or a warm-industrial lighting reference. Reject as a card if camera movement exposes its flatness or photographed perspective. |
| **A62** | [Qwantani Night (Pure Sky)](https://polyhaven.com/a/qwantani_night_puresky), Greg Zaal / Jarod Guest | Free CC0 HDR/EXR up to 24K; original **8K tonemapped JPG**, displayed at 30.31 MB | A sky-only source above the authored clinic roofline in the prologue/L5/L8. Compare it with H02/H06 before adding another texture set. |

Use each data type for its job:

- **Tonemapped JPEG:** a display image for a sky/backdrop or a deliberately fixed view. A panorama mapped onto a flat rectangle may need a projection-aware crop or conversion during art production. It provides no collision, parallax or surface roughness.
- **HDR/EXR panorama:** a high-dynamic-range source for a chosen environment-lighting workflow. Its brightness is not interchangeable with the JPEG, and an interior panorama is not a physical room.
- **PBR surface maps:** repeated materials for actual geometry; base color, normal and roughness carry different information. A downloaded displacement map is not automatically a modeled surface.
- **Decal maps:** local material variation projected onto existing surfaces. Keep bounds and receiving materials deliberate.
- **Clinic-specific art cards:** before/after parody ads, CRT promotions, score displays, magazine covers and before-photo grave portraits should remain original work tied to the fictional cast. A scenery panorama cannot fill these narrative slots.

For Poly Haven, take the **actual original asset download**. Their [license page](https://polyhaven.com/license) distinguishes the CC0 assets from website example renders and user-submitted renders. The illustrated “lone monk” and other showcase renders are not the background-file selection. Retain creator and source metadata even where attribution is not required.

## 5. License and price evidence

The detailed [source manifest](data/asset_sources.json) records the checked date, primary URLs, license evidence and exclusions. The codes keep the shortlist readable without treating all free content as the same entitlement.

| Code | Evidence and current status |
| --- | --- |
| **PH_CC0** | [Poly Haven's asset license](https://polyhaven.com/license) covers its HDRIs, textures and models. Website artwork is separate. |
| **FAB_CONFIRM** | The opened candidate pages expose no selected license text. [Fab's Standard License summary](https://www.fab.com/eula) is useful guidance, but it does not prove the acquired license for a particular item. Capture that item's selected terms/tier/date and receipt before import. |
| **CGT_RF_NO_AI** | A56 explicitly shows this license label. [Current CGTrader terms](https://www.cgtrader.com/pages/terms-and-conditions) govern incorporated-product use and the No AI variation; retain the actual item record. |
| **MCO_HOLD** | The [overview](https://mocaponline.com/pages/licensing) says unlimited projects, the [publisher FAQ](https://faq.mocaponline.com/en/articles/14068214-licensing-faq-what-can-i-use-these-animations-for) says one project per license, and the [full agreement](https://mocaponline.com/pages/standard-license) mentions a single computer. Clarify two-collaborator use, project scope and the stated user/revenue limits before spending. |
| **EPIC_SAMPLE_CONFIRM** | [Epic's Content Examples documentation](https://dev.epicgames.com/documentation/unreal-engine/content-examples-sample-project-for-unreal-engine?lang=en-US) permits reuse of examples in one's own levels. Capture the actual acquired sample terms; this is not a CC0 designation. |

Unknown prices are `null` in the JSON, never zero. A59's displayed Starter amount is recorded without applying an advertised in-cart discount. None of the entries establishes a checkout total or approves a purchase.

## 6. Rejected leads and overlap controls

| Lead | Decision and reason |
| --- | --- |
| [Modular 3D hospital environment — Madd Game Art](https://www.fab.com/listings/7e1574fd-1d28-4c6f-a612-c889c09078ef) | **Excluded.** Already explicitly skipped in source ASSETS.md. A free listing does not overturn the owner's existing art decision. |
| [Cursed Horror Gardener](https://www.fab.com/listings/e265ec55-7af2-4015-bbda-3f2d738a070b) | **Not shortlisted.** Adds an unplanned monster identity. The creator notes GLB source, possible clip/deformation issues and no AI/navigation/gameplay systems; this is not a demonstrated shortcut to the current cast. |
| [Rogland Clear Night](https://polyhaven.com/a/rogland_clear_night) | **Not shortlisted.** Its arid terrain would impose another landscape on the clinic. A62 gives a sky-only alternative. |
| [Caged Hanging Light](https://polyhaven.com/a/caged_hanging_light) and broader fluorescent collections | **Deferred.** The original FluorescentLight already fills the main ceiling-fixture role. Use A65 only if a distinct wall silhouette is needed. |
| Another generic mannequin, furnace, pipe or grave-marker bundle | **No new recommendation.** Resolve pivots, rigs, materials and collision on the existing original props before shopping for replacements. |

The selected candidates are a decision register, not an acquisition queue. A hold entry is useful because it makes the fallback explicit without silently expanding scope.

## 7. Expansion from the slice to the three-hour game

After a playable, packaged L3 slice proves its route, press encounter, rescue, powers, sound cues and comic payoff:

1. **Lock one shared architecture/material family.** Compare A52 with the earlier hospital/asylum choices only when the clinical corridor dimensions and camera language are known. Reuse the winning kit across L1/L4/L6 connecting areas.
2. **Prove one humanoid pipeline.** Confirm the skeletal target, retarget quality, foot contact, animation-driven interactions and a small set of reactions. Use variations deliberately; the four squad members do not require four independent animation libraries.
3. **Build L5 as a compact rooftop composition.** Start with original graves/fence, P01 and A55. Add a few A53 trees only if they improve the composition. A54 is optional foreground dressing.
4. **Keep later-floor specialization narrow.** L6 needs its spa movement/readability, L7 needs stage geometry and mannequin control, and L8 keeps its original phone-camera forms. New clinic assets should not erase those identities.
5. **Attach each acquisition to an acceptance result.** Record what it replaces, the exact files/terms/version, the test scene, unresolved issues and the owner decision. A candidate advances when it works in the slice's material and performance conditions.

The resulting route protects the game's strongest existing material while addressing the gaps the original prop pack cannot solve: coherent architecture, readable lighting, usable surfaces and reliable animated characters.

