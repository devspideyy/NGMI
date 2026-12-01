# NGMI — Art and atmosphere production bible

**Date:** 2026-12-01. **Status:** proposed art direction and production tests, not a completed Unreal scene. This extends the [180-minute campaign plan](../2026-11-27/CAMPAIGN.md) and [earlier art research](../2026-11-27/ART.md); it does not change canonical story, powers, floor order or locked decisions. The repository still has no Unreal project. Editor scaffolding, when generated, remains a blockout proposal rather than evidence of gameplay, lighting quality or performance.

**Direction:** make the Ascension Clinic feel like a credible institution that kept maintaining its machinery after losing sight of why anyone needed it. Its fixtures, repairs and instructions remain plausible; what those things are used to measure becomes increasingly absurd. Keep realistic materials, original caricatures, dark green ownership cues and the existing contrast colour for each floor. The comedy comes from the institution taking itself seriously.

Structured handoff: [floor_art.json](data/floor_art.json) contains eight floor briefs; [shot_list.json](data/shot_list.json) contains 24 proposed review views; [art_sources.json](data/art_sources.json) records evidence and its limits. A review view is a place to inspect the playable scene from normal player height, **not an additional room, camera cut or locked cinematic**.

## 1. Source boundaries and unchanged commitments

The art rules come from [ART_DIRECTION.md](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/ART_DIRECTION.md); story staging comes from the [newer script](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/SCRIPT.md), [scare map](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/JUMPSCARES.md) and [details](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/DETAILS.md). Existing geometry names below are from the [79-row prop manifest](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/art/props/PROP_LIST.csv); Headgear is additional. The [prop README](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/art/props/README.md) calls exported materials placeholders. This pass reviewed text and manifest evidence; it did not reopen the unavailable old thumbnails, certify every mesh, execute repository generators or import assets into UE.

Keep Kevin as the story player. The five earned powers remain Routine Combo, Silent Mewing, Bone Smash, Before Form and Smile Flash. **Before Form is six seconds of invisibility with no attack; it does not shrink Kevin or his collision capsule.** No new crawl vents, small-body routes or shrinking puzzles follow from this art plan. Touch Grass remains Kevin's separate ultimate, distinct from the secret ending. Character visuals use original parody designs and names. Bone Smash remains cartoon slapstick, with a bonk, star and PING; no realistic injury imagery. [Character contract](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/docs/CHARACTERS.md).

The existing proposed duration remains **8 minutes arrival + 161 minutes floors + 7 minutes elevators + 4 minutes ending = 180**. Floor budgets remain 17 / 21 / 23 / 20 / 24 / 18 / 21 / 17 minutes. These are design targets, not measurements. The first L3 slice is still a smaller 12–15-minute test, not the entire 23-minute chapter. Art review views and optional environmental details add no runtime allowance.

## 2. Shared visual language

### Shape, material and history

Use three recurring shapes: the **ring** for beautification and observation, the **rectangular frame** for classification and confinement, and the **ordered row** for institutional repetition. A reception queue, specimen shelf, press sequence, jury gallery and mannequin audience can share this grammar while feeling different. Break an established pattern once at the focal point: the empty Headgear hook, misaligned chair, missing photograph or cage containing an untroubled Clavicoolar. These are original composition proposals, not new plot facts.

Every surface should have a cause for its wear. Put hand polish at grips, wheel scuffs at turns, water marks below leaks, soot above the furnace aperture and clean rectangles where notices were replaced. Keep inspection handles and used switches relatively clean. Do not apply identical rust to plastic, stone, painted steel and bare metal. Do not make every wall-floor seam equally dirty: leave readable quiet areas around controls and signs.

Build a shared material family before buying another environment: painted steel with exposed-metal patches; stained concrete; glazed tile and grout; rubber/plastic; fabric; glass; controlled emissive surfaces; and localized wetness. Epic describes roughness as the control governing reflection sharpness and identifies base colour, roughness, metallic and specular as the core PBR inputs. The NGMI application is to distinguish surfaces through roughness and wear, rather than adding bright colour noise everywhere. [Epic PBR guidance](https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine).

Proposed audition starting bands, **not measured material specifications**: rough concrete 0.65–0.9 roughness; worn paint 0.35–0.65; rubber 0.65–0.85; smooth wet patches 0.08–0.25. Test them in neutral light, then in the actual floor. Keep normal detail smaller than the large wear pattern. Metallic belongs to exposed metal; paint, rust, fabric and stone remain non-metal surfaces. Actual source maps take precedence over these audition ranges.

### Green means ownership; safety needs another cue

Retain **#46FF86** as the clinic's recurring emissive colour. It is a swatch and branding reference, not a promise that every rendered pixel or light should match that display value. Green can belong to the Concierge, a hooked character, a restorative ring light or a terminal. Therefore green alone cannot mean safe.

Give a restorative ring light a consistent complete-circle silhouette, stable floor pool, recognizable standing area and explicit interaction/state feedback. Give a dangerous process a distinct moving mechanism, warning icon and cadence. Use a restrained broken-light animation as an atmospheric variation, not the only warning. Controls need text or symbols and a physically obvious handle. Maintain those distinctions in grayscale, with reduced flicker and at the lowest supported visual settings.

The environment should generally have one obvious subject, one route cue and one secondary story clue at a time. Keep the player's next useful action more legible than ornamental screens. Preserve uncertainty about the clinic's intent while making immediate movement and danger understandable. Frictional's horror lessons warn against relying on isolated monsters or jump scares; its discussion of imaginative gaps supports suggesting unseen spaces and causes. NGMI applies this through partial views and changed return routes, not through hiding essential instructions. [Horror lessons](https://frictionalgames.com/2019-10-9-years-9-lessons-on-horror/), [Gaps of the Imagination](https://frictionalgames.com/2017-06-gaps-of-the-imagination/).

### Lighting order and post process

Work in this order: **scale and sightlines → neutral materials → exposure → focal lighting → clinic green → floor accent → restrained atmosphere → grade**. Check the frame before fog, grain, vignette or aberration. These effects should reinforce a readable image, not rescue one.

The existing art document's Three.js intensity and UE candidate values are not a physical conversion. Establish exposure and actual fixture scale in the selected engine build before choosing intensities. Start the L3 comparison with fixed exposure; once the look is stable, evaluate a restrained exposure range across turns toward and away from the furnace. Epic distinguishes fixed manual exposure from histogram/basic adaptation and provides local exposure to retain highlight and shadow detail. Test those controls rather than copying a universal EV value. [Epic exposure documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine/auto-exposure-in-unreal-engine).

Pair important emissive fixtures with controlled real lights. Epic cautions that small, very bright emissive sources can produce Lumen noise. A ring-light mesh must remain visually identifiable without being the sole dependable illumination of a control, face or landing. Tune bloom separately so the circle, teeth and display lettering keep their shape. [Epic emissive guidance](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-emissive-material-input-in-unreal-engine).

Use fog to separate distant machinery and reveal selected beams; keep the nearby floor, controls, character outline and retreat route clear. Epic documents temporal trails from fast-changing lights in volumetric fog and a per-light contribution control. Sweep the phone torch and trigger a representative flash while inspecting motion; reduce or disable its fog contribution if trails obscure the scene. Also inspect the scene with volumetric fog absent. Do not require fog or high-quality reflections to understand gameplay. [Epic volumetric fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine).

Epic links above are live documentation and currently may display a newer preview version than the team's candidate build. They establish concepts and known tradeoffs; verify settings in the selected project version. No performance figures or tested engine results are claimed here.

## 3. Eight floor art briefs

Everything in the following room treatments is a proposal layered onto the cited source locations and events. Exact placements, lighting ratios and route widths must follow a tested blockout.

| Floor and target | Fear / contrast | Material and spatial identity | First read, navigation and story evidence | Sensory / comedy discipline |
|---|---|---|---|---|
| **L1 Waiting Room — 17 min** | Waiting to be judged; dirty fluorescent white | Worn vinyl seating, pale tile, painted wall panels; orderly rows facing a desk that feels too authoritative | Show desk, ticket system and inaccessible elevator together. A clean ring-light pool marks consultation space. The identical before/after ad and repeatedly issued 5 should tell the same institutional joke. Keep the bell recognizable before Brenda's encounter. | Fluorescent hum and slowed muzak; leave a gap for Brenda's short line. Let the chair turning sell JS_01 before adding a large effect. Put optional magazine copy where the player can safely stop. |
| **L2 Mewing Catacombs — 21 min** | Loss of bodily control; teal against green | Wet brick at channels, dry service ledges, specimen glass and elastic silhouettes; recurring arches establish distance | The jar wall is a lit shelf against a darker recess, not a whole glowing wall. Show the empty Headgear hook with its neighbors. A dry continuous edge and repeated landmark pipe lead back to the refuge. Give steam vents a visible state as well as sound. | Distinct water, rubber and quarter-turn clicks; preserve Mouth Breather cues. Grandpa's lecture may be funny without masking the route or enemy warning. Contrast a small dry refuge with the wet open cistern. |
| **L3 Bone Smash Basement — 23 min** | Industrial force; furnace orange | Heavy painted frames, bare worn edges, soot, concrete and open grating; broad vertical furnace/cage arrangement | From the overlook show the cage hanging over the furnace, route entry and control landmark. Press frames repeat; the rescue interrupts that rhythm. The used control is clean enough to find. After rescue, show the opened return route. | Slow furnace breath, separate metal warning and cartoon BONK. Hold the sign's flip and PING clear of unrelated PA/chat. Preserve a quiet practice pocket before the four-sniper reveal. |
| **L4 Rating Chamber — 20 min** | Being exposed and measured; surgical cold white | Clinical tile, hard enamel, dark gallery, clipboard paper and surgical metal; frontal courtroom symmetry | Judge bench and scoreboard dominate; the observation gallery surrounds rather than obscures the player. The Chair's lamp and wheel silhouette remain recognizable on the return route. Repeated symmetry lines point toward the judge; they are not fake walkable routes. | Dry institutional acoustics and conspicuous paddles. The music-switch joke happens in its scripted window. Keep target and prompt contrast constant through lighting/music phases. |
| **L5 Glow-Up Graveyard — 24 min** | Being forgotten and confronting an old self; moonlight blue | Damp stone, grass, dead wood, braces-like fencing and personal photos; two legible garden loops around a crypt/dead-tree landmark | The roof garden remains part of the clinic, with its wall and tower context visible. Oliver's light defines the escort's usable path; broad shapes remain readable in the baseline darkness. The Mum grave and fresh flowers receive a quiet viewing pocket. | Exterior air, grass/stone steps and localized cloth/breathing. Before Form changes visibility, never body size. Protect the script's long pause after the Before Photo's sincere line; allow the authored Oliver release afterward, not an added random joke. |
| **L6 Lathered Spa — 18 min** | Comfort becoming unreliable; pink spa neon | Glazed tile, soft towel piles, worn chrome, shallow water and opaque foam masses; a continuous dry perimeter | Show the dry route and pool boundary before sliding. Foam has a distinct footprint, not just a wet-looking material. Water-height landmarks and hose silhouette remain visible in each authored flood state. Place price-list comedy on the safe perimeter. | More breathing space, soft steam and clear tile changes. Preserve the floor as the breather. The slipping Ghoul can be funny without obscuring Kevin's landing or safe direction. |
| **L7 Runway of the Damned — 21 min** | Performing under constant scrutiny; stage magenta | Stage wood, velvet, dressing mirrors, hoodies and mannequin plastic; a bright runway between dark occupied seats | Stage, safe wings and the first vent are readable before escalation. Use static crowd silhouettes at distance; reserve articulated attention for selected near mannequins. The APPLAUSE sign's unanswered demand supplies a silent joke. | Stage air and restrained audience creaks leave room for pose/attack cues. Do not turn every mannequin simultaneously except the authored scare. Preserve the sandwich walk's ordinary, player-controlled quality. |
| **L8 Front Camera — 17 min** | An image becoming a prison; screen white/blue | Black glass, broad notification surfaces, machined camera rings and the Exit Mirror; one coherent arena rather than many floating puzzles | Lens, protected mirror station, cover islands and exit remain distinct. A direct symbol/state cue supplements any reflection-based information. Make the rear-camera control's interaction affordance readable before the payoff; a polished reflection alone is insufficient. | Retain the final lift's silence and its deliberate no-laugh exception. Large screen changes use reduced-flash alternatives. The final visual release reveals ordinary Kevin and the outside world without redesigning the ending. |

**Arrival and endings:** headlights reveal authored road evidence by position; use distant horizon imagery only beyond reachable geometry. Preserve the clinic silhouette, parking context and Sam/location callbacks. At departure, reuse entrance geometry in a calmer light arrangement. Do not introduce a second outdoor production kit or a new playable district.

## 4. Environmental storytelling that earns its cost

For every dressed vignette write a three-part note: **what someone was trying to do → what interrupted it → what remains visible**. This converts clutter into evidence. Worch and Smith's GDC slides explicitly discuss discernible chains of events and tying scenes to the larger premise. Frictional's SOMA pillars similarly require placed details to make sense in the story. These inform the method; the NGMI scenes below are our proposals. [Worch/Smith slides and notes](https://www.worch.com/files/gdc/What_Happened_Here_Web_Notes_Small.pdf), [SOMA pillars](https://frictionalgames.com/2013-12-the-five-foundational-design-pillars-of-soma/).

- **L1:** somebody repeatedly asks for a different number; discarded 5 tickets gather beside the machine while its output slot is polished from use. Reuse the existing ticket/machine, no new animation required.
- **L2:** the rack used to hold one more mask; an empty clean hook, stretched band and nearby numbered label suggest the missing Headgear. Keep its subsequent movement as the existing encounter.
- **L3:** staff repeatedly reset a safety record; the zero is cleaner than the rest of the Days Since sign, and the control below bears wear. Let JS_07 provide the current reset. Do not add an injury narrative.
- **L4:** the institution judges its own furniture; the existing door score has a carefully maintained frame while human records are piled carelessly. Reuse the scoreboard and paper decals.
- **L5:** someone still visits one grave; fresh flowers and a cleared grass edge frame the existing Mum epitaph. Do not bury that beat in a dense wall of jokes.
- **L6:** staff promise serenity while improvising flood control; towels have been stacked above a water mark, leaving the dry path visually continuous. Reuse towels and bench.
- **L7:** a performer kept checking an angle; a small clean patch on a dirty mirror and repeated tape marks support the existing dressing notes. Keep the route to the vent readable.
- **L8:** the same institution has been producing the images all along; familiar ring silhouettes, ticket numbers and interface framing recur at camera scale. This is visual continuity, not an added explanatory cutscene.

Localized decals can modify colour, roughness and normals and help break repetition; Epic documents both their effect and receiving-material behavior. Use a small reviewed decal library for these causal marks rather than hundreds of unrelated stains. [Epic decal materials](https://dev.epicgames.com/documentation/en-us/unreal-engine/decal-materials-in-unreal-engine).

## 5. L3 look development recipe

### The seven review areas

1. **Entry overlook:** foreground rail or doorway; middle-distance press route; cage over the furnace as the main subject. Preserve a visible approach to the lower route. The open-roof scaffold is a review aid; eventual ceilings and shell must be rechecked against this sightline.
2. **Press lane:** view the first press from outside its danger footprint. A visible motion cue, dedicated warning and retreat pocket teach the trap. Put the Days Since sign beside the impact area so the joke and cause share one view. The first close slam remains the existing JS_07, not an undocumented new lethal surprise.
3. **Lower control:** the control is an obvious secondary landmark reached through the machinery loop. Trace a cable/conduit or repeated service stripe toward the cage as an art cue; do not imply that every decorative pipe is an interactable puzzle.
4. **Cage and rescue landing:** cage remains **hanging over the furnace before rescue**, as SCRIPT 3.2 specifies. The scaffold's landing marker is only a future staging target. Do not call its proxy lowering animation, rescue interaction or NPC behavior complete. Keep a clear face silhouette against warm light and room for the authored bonk handoff.
5. **Return and safe practice:** the rescue opens a recognizable return/service loop. Keep props out of the turn and landing. Use a quieter lighting state and one practice target before exposing Kevin to the squad. Teach the same Bone Smash action and feedback he will need next.
6. **Upper sniper catwalk:** expose the four squad positions in a readable sequence; cover silhouettes and the exit should be visible beforehand. Place the optional mirror where it supports JS_09 without becoming the sole warning. Compose a clean focal area for the first PING while keeping the view player-controlled throughout; add no camera cut or forced turn.
7. **Exit and changed return view:** from safety, see that the cage is empty and the route has changed. Preserve Clavicoolar's puddle/angle outro and leave the elevator prompt readable. This view pays off the rescue without another model or fight.

### Minimum kit and authored states

Use existing `SM_BonkPress_Frame`, `SM_BonkPress_Ram`, `SM_HangingCage`, `SM_Furnace`, `SM_Catwalk_400`, pipe straight/elbow/valve, `SM_RingLight`, `SM_FluorescentLight`, `SM_DaysSinceSign`, `SM_HammerPegboard`, `SM_BonkHammer` and `SM_PracticeHelmet`. Mesh names establish candidates, not verified runtime readiness. Preserve the ram as a separate moving part; verify cage opening/moving components before a rescue implementation. The manifest's Catwalk_400 bounds are 4.040 m; use a verified intended snap/pivot contract, not its outer bounds as the grid pitch. [Manifest](https://github.com/devspideyy/NGMI/blob/16b37cb74df664ba6950c3f612684579785674ca/art/props/PROP_LIST.csv).

Only fill demonstrated gaps: shell walls/floor/ceiling, safe stairs and landings, simple control housing, cover blocks, limited railing connectors, a non-gameplay cable run, safety pictograms and reviewed material instances. A new industrial-shell candidate is an audition, not a reason to replace the furnace, cage, presses or catwalk. Keep decorative machinery outside the traversable envelope.

Capture the same review views in **neutral validation**, **pre-rescue**, **post-rescue/practice**, **sniper warning**, **PING payoff**, and **exit recovery** states. These are proposed state names for comparison; they are not implemented events. The furnace can remain stable while a few controlled practicals change emphasis. Avoid turning the entire scene green or black for every state.

### Build-and-review order

1. Place shell and proxy landmarks. Inspect from player height with no fog or grade. Confirm the cage/furnace relationship, first route, control and retreat space.
2. Audit candidate props: scale, pivot, material slots, normal direction, collision envelope and separate movable parts. Confirm character passage and camera clearance before final dressing.
3. Apply the first four earlier surface candidates to test pieces: painted concrete, damaged concrete floor, rusty metal and rusty grate. Compare under neutral light before green/orange lighting.
4. Set a reproducible exposure and fixture state. Save reference captures facing the furnace, facing away and turning between them. Inspect whether controls and Clavicoolar's outline survive.
5. Light cage/furnace and the first route. Add service green only after the focal read works. Give cover edges and catwalk floor enough separation from their backgrounds without making every edge glow.
6. Add a small number of causal marks, the sign and one pegboard vignette. Check that a quarter-size capture still has the same focal hierarchy.
7. Add restrained steam/fog. Sweep the torch and test fast light changes; compare with fog off. Remove any effect that hides the warning, landing or control.
8. Recheck at representative low settings, reduced flicker/flash, motion effects off, captions on, and alternate FOV settings. Capture failures as images with exact viewpoint and settings.
9. Ask first-time viewers to identify the rescue target, route and threat cue without explanation; then test actual movement when the project exists. Record confusion and revise. Passing a still-image review does not establish encounter fairness or playability.

The output of look development is one approved reusable room treatment and a documented comparison set, not a claim that the full floor is finished. Anshar's developer interview describes lighting and player-light changes as part of story and level work; apply that lesson by testing the phone torch inside the scene early. [Epic interview with Anshar](https://www.unrealengine.com/developer-interviews/layers-of-fear-reimagines-horror-with-unreal-engine-5?lang=en).

## 6. Power readability and comedy timing

| Existing power / event | Proposed visual treatment | Readability guardrail |
|---|---|---|
| Routine Combo | Four numbered pictograms with unmistakable completed/current states; brief material/hand response | Never encode order only by colour; no added timing restriction |
| Silent Mewing | Stable active icon and subtle closed-mouth gesture; suppress decorative player-noise cues consistently | Do not confuse ambient breathing with Kevin making a gameplay noise; audio contract owns detection |
| Bone Smash | Existing cartoon star, small +BONE feedback, readable active state; first PING gets visual space | No injury detail; low-effects mode retains text and state; player can still see danger |
| Before Form | Reduced hand opacity/outline and six-second state feedback | Unchanged camera height, body scale and collision; no new access mechanic |
| Smile Flash | A legible cone and enemy reaction rather than a compulsory white screen | Reduced-flash presentation must communicate activation and stun equally clearly |
| Touch Grass | A distinct brief ordinary-world treatment, with an explicit ultimate state | Do not confuse its effect with the secret early-exit ending or silently change healing balance |

Use the source rule **scare → breath → joke**, usually within its approximately ten-second release window. Keep the source exceptions: the final elevator has no laugh, and L5's sincere pause must complete before Oliver's authored release. Optional graffiti reads and PA/chat can wait; danger telegraphs, required instructions and character lines take priority. Do not add fixed-duration camera locks to force players to notice a joke. Build the composition so a player who looks naturally sees its setup and payoff.

For L3, stage the press impact and zero flip together; stage the Blob's two halves against a quiet background; reserve clear space around Clavicoolar's first PING; give the snipers' exit a visible route. Repeating background bonks should not repeatedly trigger the same punchline. Persist one-shot gag state with checkpoint design rather than replaying a long introduction after every retry.

Frictional's audio team describes distinct sound worlds and grounded source character. NGMI should likewise let a listener distinguish tile, wet brick, grate, grass, stage and glass spaces. The separate audio plan owns score, ducking, warning priority and implementation; these art briefs identify the surfaces and sources that must agree with it. [SOMA — Behind the Sound](https://frictionalgames.com/2015-09-soma-behind-the-sound/).

## 7. Reusable art backlog and stopping rules

These are proposed production tasks, not completed work or effort estimates. **P0** proves L3; **P1** extends approved rules; **P2** is optional polish. Each task ends in a reviewable result.

| ID | Priority | Task and dependency | Acceptance / artifact |
|---|---|---|---|
| ART01 | P0 | Capture neutral L3 reference views after shell placement | Seven views identify target, route, cover and exit; no dependence on fog |
| ART02 | P0 | Audit the original L3 prop batch | Scale/pivot/collision/material/movable-part report; unresolved cage/ram work explicit |
| ART03 | P0 | Build shared concrete and painted/bare steel material tests after ART02 | Neutral and green/orange comparisons; scale and roughness recorded |
| ART04 | P0 | Establish one exposure and fixture comparison after ART01/03 | Furnace-facing, away-facing and turning captures; controls remain legible |
| ART05 | P0 | Build ring-light safe-state presentation after ART04 | Circle, standing area and state readable without colour or bloom |
| ART06 | P0 | Finish Days Since sign and press warning framing | Cause, warning and joke visible; warning independent of flicker and PA |
| ART07 | P0 | Stage rescue/bonk/PING art contract after ART02/04 | Pre-rescue cage above furnace; safe landing; readable cartoon feedback; no claim of scripted behavior |
| ART08 | P0 | Test fog, torch and reduced-effects presentation | Matching views with fog on/off; motion trails do not hide cues |
| ART09 | P0 | Establish screenshot/issue log and first-time visual review | Exact viewpoint/settings/state captured; unresolved comprehension issues listed |
| ART10 | P1 | Create shared sign, poster, notice and marker decal templates | Editable fictional text; readable at intended distance; deliberate wear |
| ART11 | P1 | Produce one first-read and one return/payoff view per later floor | Existing props and floor identity retained; no new traversal requirement |
| ART12 | P1 | Build L2/L6 wetness and dry-route variants | Gameplay surface states distinct at low settings; no water simulation claim |
| ART13 | P1 | Create L5 photo/grave vignette using original Kevin art | Character continuity and protected quiet composition; no real likeness |
| ART14 | P1 | Validate reflection-dependent staging in L4/L8 | Required cues survive chosen low-quality fallback; actual reflection technique separately tested |
| ART15 | P1 | Match character silhouette/power VFX to scene lighting | Five powers distinguishable; Before Form changes neither scale nor collision |
| ART16 | P2 | Add selected changed-room details and distant implication | Each detail has cause/effect note and a removal option; no critical clue hidden in optional art |

Stop asset sourcing when the approved shell, existing signature props and shared materials cover the seven L3 review areas. Stop adding grime when it competes with action. Stop adding dynamic lights when a fixture no longer improves a named view. Broaden art production only after the small room treatment and traversal tests expose the actual gaps. This approach preserves the existing material and gives each increment a concrete purpose.

## 8. Review checklist for the first real UE scene

- **Fiction:** cage begins over furnace; named props and characters match the script; no new power or lore premise is smuggled into a layout.
- **Read:** target, route, warning and recovery space remain understandable from player height and during movement.
- **Material:** plastic, tile, paint, metal and concrete respond differently; wear has a cause; imported placeholders are acknowledged.
- **Light:** exposure remains controllable; no mandatory cue is carried only by green, bloom, flicker, fog or reflections.
- **Tone:** fear has time to form; each authored joke can land; L5 sincerity and the last elevator are protected.
- **Scope:** review shots reuse existing rooms and events; the 180-minute plan and L3 slice distinction remain intact.
- **Evidence:** captures, tested settings and unresolved issues are recorded; concept images and scaffold views are never labeled shipped gameplay.

All numerical starting values and art interpretations above are proposals for testing. Exact source evidence and retrieval notes are in [art_sources.json](data/art_sources.json).
