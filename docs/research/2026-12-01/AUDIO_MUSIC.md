# NGMI — music and audio production plan

**Research date: 2026-12-01. Status: proposed implementation, grounded in the existing story.**

Build the Level 3 slice around readable machinery, one distinctive original BONK/PING family, protected dialogue, and short musical passages separated by silence. Use stock material to test those functions. The final three-hour campaign should have a small original score whose themes change with the clinic and Kevin, with purchased effects filling specific recording gaps.

This increment contains **14 audio candidates: 13 new candidates plus one revalidated reuse**, Kenney Impact Sounds (previous register S03, now AUD12). It also contains **42 cue/event records, eight director states, and 42 primary-source records**. No audio was purchased, downloaded, listened to, imported into UE, or tested in a packaged build. Product descriptions establish advertised contents; suitability judgments below are audition hypotheses. Prices are retrieved public-page displays, not checkout quotations.

The source of fiction is the expanded prop-pack branch at 16b37cb74df664ba6950c3f612684579785674ca, especially SCRIPT, LEVELS, CHARACTERS and JUMPSCARES. This plan retains the user’s three-hour target and the previous campaign proposal. UE 5.8.4 remains the existing stable candidate; the installed version must pass the project’s package/import gate. Some live Epic documentation defaults to 5.9, so confirm corresponding nodes and properties in the pinned editor before implementing.

## 1. What to use first

### Level 3 acquisition and audition decision

| Need | Selection | Why it earns a place | Gate before use |
|---|---|---|---|
| Temporary music | **AUD01: Tim Beek, Horror Music Pack** | The creator’s file list identifies usable loop and reduced-melody versions; a smaller first purchase than a broad premium library. | Inspect delivered license and files, then audition in the scene. |
| Initial musical sequence | Industrial Chasm Loop (0:39), Dark Movement No Melody Loop (0:48), Chase Theme Orchestral Loop (0:39) | Concrete starting choices for furnace arrival, movement under dialogue, and the short action phase. | These are separate mixes, not a verified synchronized stem set. Transition between them; do not stack them. |
| Basic impacts | **AUD12: Kenney Impact Sounds**, revalidated S03 | Free CC0 pack with 130 advertised files. Suitable for auditioning physical interaction stand-ins. | Select actual files, check variation and tone, record filenames and license. |
| Signature gag | **Make original BONK, bullet clink and PING** | These must belong to NGMI and support the exact dramatic timing. | Test with the speech, slow motion and multiple hits; avoid realistic injury sounds. |
| Cage/press detail | Own recordings first; **AUD13 METALLIC** if a gap remains | A small targeted pack can cover metal contact without a giant library. | Resolve delivered terms, current price and collaborator access. |
| Blob/foam texture | Own rubber, jelly or soap recordings; **AUD14 SLIMY TEXTURE** only if needed | A controllable physical texture is more useful than generic monster material. | Reject selections that suggest flesh or injury. |
| Alternative music | **AUD02 Ovani Horror Vol. 2** | Advertised intensity variants are useful if the first audition fails. | Prove native UE looping; the product’s seamless-loop claim refers to its own plugin. |

The Tim Beek pack page displayed **USD 7.50 sale / USD 15 regular**. Use USD 15 as the planning allowance, excluding tax; the exact purchase is unapproved. Its creator-linked inventory lists 67 file entries, including versions and stingers, rather than 67 different compositions. The product supplies WAV/OGG and a Premium license document. [Product](https://timbeek.itch.io/horror-music-pack) · [Creator file inventory](https://docs.google.com/document/d/e/2PACX-1vSWkxtlHOvwlcVpsmgtAUvMlireLzSeSVQahsWrzzZFFXg5eI6pywAFyh2dpN7vyM3s5xPk3EvPsg43/pub)

A zero-purchase technical test can use original placeholder tones/recordings plus the CC0 sources. That proves routing, transitions and gameplay readability without deciding the final music. Do not purchase both music alternatives merely to increase the library.

### The complete shortlist

All rows remain **unauditioned**. Full rights, source URLs, price observations, uncertainties and credit text are in [audio_candidates.json](data/audio_candidates.json).

| ID | Specific creator product/track | Observed price | NGMI role and decision |
|---|---|---|---|
| AUD01 | Tim Beek — Horror Music Pack | USD 7.50 sale; 15 regular | First L3 music audition; Premium commercial license. |
| AUD02 | Ovani — Horror Music Pack Vol. 2 | USD 25 sale; 50 regular | L3 alternative. Ten compositions with five premixed versions each; no verified isolated stems. |
| AUD03 | Ovani — Sci Fi Horror Music Pack Vol. 1 | USD 25 sale; 50 regular | Later L8 electronic atmosphere audition. Same distinction between versions and stems. |
| AUD04 | Dark Fantasy Studio — HAUNTED | EUR 2.70 sale; 9 regular | L2/L5 alternative. Advertised normal/seamless versions; clarify credit wording. |
| AUD05 | Scott Buckley — Descent | Free with attribution | Short arrival/L2 reference. Full mix; not an assumed gameplay loop. |
| AUD06 | Scott Buckley — Machina | Free with attribution | L8 electronic reference; keep glitches distinct from actionable UI. |
| AUD07 | Scott Buckley — Sanctuary | Free with attribution | L5 atmosphere comparison after the sincere scene, never over its protected silence. |
| AUD08 | Abstraction / Tallbeard — FREE Music Loop Bundle | Free/name-your-price | Quartz learning and possible diegetic muzak audition; select appropriate instrumentation. |
| AUD09 | Ovani — Horror & Suspense Sound FX Pack Vol. 4 | USD 10 sale; 20 regular | Optional authored texture/stinger layers; 178 advertised sounds do not all belong in the game. |
| AUD10 | BOOM — Cinematic Horror, Construction Kit | Product range USD 139–269; chosen edition/type unresolved | Defer. Raw creaks, scrapes and vocal material for later bespoke design. |
| AUD11 | BOOM — Harbor & Industrial | USD 139 displayed; license type unresolved | Defer. Interior machine-room material if a specific ambience gap survives testing. |
| AUD12 | Kenney — Impact Sounds | Free CC0 | Revalidated prior S03; first free effects audition. |
| AUD13 | Noise Alchemy / Dark Fantasy Studio — METALLIC | Product EUR 9; creator index also shows 2.70 | Targeted metal alternative. Conflicting public displays: budget 9, verify checkout. |
| AUD14 | Noise Alchemy — SLIMY TEXTURE | EUR 2.70 sale; 9 regular | Optional Blob/foam texture; four advertised loops among 14 effects. |

Price and inventory sources: [Ovani horror](https://ovanisound.com/products/horror-music-pack-vol-2), [Ovani sci-fi](https://ovanisound.com/products/sci-fi-horror-music-pack-vol-1), [Ovani SFX](https://ovanisound.com/products/horror-suspense-sound-fx-pack-vol-4), [HAUNTED](https://darkfantasystudio.itch.io/haunted), [Descent](https://www.scottbuckley.com.au/library/descent/), [Machina](https://www.scottbuckley.com.au/library/machina/), [Sanctuary](https://www.scottbuckley.com.au/library/sanctuary/), [Tallbeard](https://tallbeard.itch.io/music-loop-bundle), [Cinematic Horror](https://www.boomlibrary.com/sound-effects/cinematic-horror/), [Harbor & Industrial](https://www.boomlibrary.com/sound-effects/harbor-industrial/), [Kenney](https://kenney.nl/assets/impact-sounds), [METALLIC](https://darkfantasystudio.itch.io/metallic-sfx-pack), [SLIMY TEXTURE](https://darkfantasystudio.itch.io/slimy-texture-sfx-pack).

## 2. Rights that change the selection

“Royalty-free” does not settle attribution, source sharing, soundtrack sales, team access or automated platform claims. Keep the exact receipt/license version with each acquired file and record its source in docs/ASSETS.md before committing permitted content.

| Family | Verified permission or constraint | Production consequence |
|---|---|---|
| Tim Beek Premium | Commercial games/films/video and editing allowed; no credit requirement. Source/standalone music redistribution and user Content ID claims prohibited. | Obtain the supplied PDF; confirm collaborator access and how third-party gameplay streams/claims are handled. A separate-tracks archive does not establish instrument stems. |
| Ovani | Integrated commercial games, streaming and VOD covered; music/SFX credit optional. Standalone redistribution and conflicting copyright claims prohibited. | Keep raw files out of public source; confirm license holder/team access. Product versions are alternatives until alignment is inspected. |
| Scott Buckley | Track pages declare CC BY 4.0; his guidance asks for video-description attribution and warns of claims without it. | Useful free references, but public players’ videos create an attribution/claim workflow. Do not label these universally “streamer-safe.” |
| Dark Fantasy Studio / Noise Alchemy | Creator catalog permits commercial projects. HAUNTED requests credit; general site says attribution unnecessary. Individual SFX pages vary in detail. | Retain the more conservative credit, obtain exact transaction terms, and clarify raw sharing and claims. “Copyright-free” marketing is not a CC0 dedication. |
| BOOM | Synced commercial game use permitted; single-user and multi-user licenses differ. Buyout and subscription have materially different terms. | Current pages combine annual labels with perpetual marketing. Resolve edition, seats and license type before budgeting a purchase; no slice dependency. |
| CC0 sources | Creator dedication permits commercial use, modification and redistribution without required attribution. | Preserve provenance and optional credit. CC0 cannot guarantee an external platform will never make an erroneous claim. |

Primary terms: [Tim Beek Q&A](https://timbeek.com/q-and-a), [Ovani terms](https://ovanisound.com/policies/terms-of-service), [Scott usage guidance](https://www.scottbuckley.com.au/library/using-this-music/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [DFS creator catalog](https://darkfantasystudio.itch.io/), [DFS general license summary](https://darkfantasystudio.com/accueil), [BOOM EULA](https://www.boomlibrary.com/terms-conditions-regular/), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

For a Scott track, the in-game credit should identify track, Scott Buckley, source and CC BY 4.0, link the license, and indicate edits. Owned trailers/previews must also follow his description-credit guidance. His usage page adds restrictions around isolated redistribution and fingerprinting; this plan does not assume those supplementary statements rewrite the CC license. Resolve any intended use beyond synchronized game/preview music separately.

A final original-score agreement should explicitly cover both composition and recording, interactive edits, stems, trailers, demos, patches, worldwide commercial distribution, and monetized player gameplay/streams/VODs. Agree a Content ID policy that does not claim ordinary gameplay, and a claim-release contact. Specify exclusivity or copyright transfer separately from the act of commissioning: custom music can still be non-exclusive. Soundtrack-album distribution is a separate deliverable. All voices remain original performances; no real-person imitation or cloning.

## 3. An original NGMI musical identity

**Composition brief, not finished music:** the clinic sounds like a cheerful service institution whose systems have become obsessive. Its motif can start as five attacks in one 4/4 bar: pitches D–A–E-flat–A–D, with durations 1, ½, ½, 1, 1 beats. A composer should develop and revise this sketch after audition; it is not an asserted unique or cleared finished melody.

Use a small shared palette: inexpensive electric piano, restrained dry metal, soft synthetic ring-light tone, telephone bandwidth and a human breath-like texture. Reserve the bright PING for the blocked-headshot joke. At the resolution, lift the motif’s E-flat toward E and remove the clinical processing. This lets the same institution sound bureaucratic, dangerous, absurd and finally ordinary without borrowing a famous theme.

Score the change in a scene, then let the room speak. Start with roughly **20–30 minutes of unique composition** plus alternate stems/edits for the full campaign, subject to composer quotation and playtests. This is a workload proposal, not a demand for continuous music across 180 minutes. Eight floor themes alone are insufficient: quiet story beats, boss transitions and short endings need authored entries/exits.

| Section | Sound identity and motif treatment | Essential restraint / handoff |
|---|---|---|
| Arrival | Original radio ident, car/rain/wipers; faint clinic motif becomes local at the building. | No long new driving chapter; use the approved arrival route and trigger positions. |
| L1 Waiting Room | Polite electric-piano muzak, fluorescent room tone, ticket/bell/stamp punctuation. | Announcements are legible; a healing ring has an explicit gameplay identity beyond green color. |
| L2 Mewing Catacombs | Breath, drip, rubber tension, small metallic clicks; motif fragments rather than a beat carpet. | Listening tasks remain mostly unscored. Dr. Meow humming is character speech with translated subtitles. |
| L3 Bone Smash Basement | Furnace breath and metal pulse; motif on tuned metal, then dry comic BONK/PING punctuation. | Cage is suspended over the furnace. Safe conversation staging and ducking protect its dialogue. |
| L4 Rating Chamber | **Canonical aggressive orchestra → stopped music → smooth lounge jazz → hardstyle at 170 BPM.** Recompose all three around the shared motif. | Preserve the pen-click genre gag and actual silence on defeat. No licensed recognizable genre parody. |
| L5 Glow-Up Graveyard | Exterior air, grass/stone steps, sparse distant piano. Warmth follows recognition rather than overpowering fear. | Before Photo exchange uses wind and one cricket; no score, PA, random chat or extra joke until the authored release. |
| L6 Lathered Spa | Spa ident, tiled-room reflections, foam slide, restrained pump rhythm. | A perceptible breather. Do not carry L5’s most oppressive bed unchanged into it. |
| L7 Runway of the Damned | Original runway pulse, shoes, scorecards, vent mechanisms. | Sandwich walk strips the performance away. Required Kareem messages survive the combat chat filter. |
| Lift 7→8 | **Static then silence**, missing muzak/ads, close Concierge whisper. | The source’s deliberate no-joke exception. Provide a clear mono alternative to the near-ear effect. |
| L8 Front Camera | Motif transformed into glass/notification rhythm; phases reveal its identity as the Concierge. | One ally line at a time. Gum, rear-camera turn and final quiet lines need space. |
| Endings/coda | One motif family: grand arrival yields to ordinary street sound; “Fine” is warm and unforced. | Keep secret Touch Grass ending separate from Kevin’s five-second ultimate cue. |

## 4. Director, mix and cue contract

The proposed music director selects one of eight defined states. The cue file uses **music_direction** for human intent, **director_state_requests** for valid state names, and separate **audio_actions** for ducking, accents and playback. A direction such as “recovery” is an instruction to clear the encounter owner and re-evaluate; it is not a ninth undocumented state.

| State | Rank | Entry and release rule |
|---|---:|---|
| ResetOrLoading | 100 | Pause suspends valid playback and releases on resume; death/load releases after world/audio state is rebuilt. |
| ProtectedStorySilence | 95 | Named story token; release on a specific completion or abort path. |
| Boss | 90 | Chapter confirms a boss phase; surrender/defeat/exit clears it. |
| Chase | 80 | Actual pursuit/attack. Start with a six-second clear period before stepping down. |
| Suspect | 60 | Investigation evidence sustained for one second; five seconds clear to leave, four-second minimum dwell. |
| Explore | 40 | Valid lower-intensity area state; phrases can leave 30–90-second authored unscored windows. |
| DiegeticOnly | 20 | Listening task, local muzak or chapter transition. |
| Idle | 0 | No request. Silence is a legitimate fallback. |

These are **proposed starting values**, not engine requirements. Use request owners/tokens: a doorway proximity callback must not cancel a boss, and a destroyed actor must release its token. State requests have scene/phase IDs so an old callback cannot restore an earlier chapter’s music. Because DiegeticOnly ranks below Explore, entering a listening task or ordinary transition must replace or suppress that area’s Explore request; restore the appropriate background request on exit. Actual danger can still override it. Mandatory scripted silence uses ProtectedStorySilence.

Music state, loudness ducking, scare permission and dialogue priority are separate. A single narrative silence token suppresses score and optional chatter while leaving essential speech and actual hazard warnings available. Scares remain authored events with saved consumed IDs; a music timer never creates a new scare.

For an essential line, start with a **6 dB music reduction and 3 dB ambience reduction**, a short approximately 80 ms attack, then a 0.5–1 second release after the line/response beat. These are audition values. Do not lower hazard telegraphs with the ambience category. Store active speech/scene tokens and derive the strongest requested duck; do not multiply a fresh duck every time another subtitle appears. Release on line end, cancellation, death, map change and failed playback.

Story instructions outrank reactions, reactions outrank random PA, and random PA outranks optional chat. Ordinary chat is text plus a buzz, as written. The explicit L7 sandwich-walk messages are essential story exceptions to the generic “no chat in combat” rule.

### Level 3 event sequence to implement first

| Cue IDs | Beat | Audio behavior | Acceptance |
|---|---|---|---|
| AC018/021 | Furnace/cage introduction | Sparse bed, then voice space; physical cage detail does not bury directions. | Player can identify the control goal. |
| AC019 | Press hazard and JS_07 | Warning → stroke BONK → release, driven by the hazard state. | Reduced/Off removes scare excess while keeping the warning. |
| AC020 | Blob drop/split | Soft landing and distinct squeaks; bound repeated voices. | Several Blobs cannot mask the press. |
| AC022 | Gift demonstration | Quiet before the tiny cartoon tap; motif after the reaction. | No duplicate gift/fanfare on reload. |
| AC023 | Four snipers | Clear target/shot warnings, stagger important messages. | Readable in mono and without reflection pixels. |
| AC024 | First PING | Clink, original PING, space, reaction. Normal pitch through slow motion. | Actual blocked headshot triggers one event. |
| AC025 | Kevin’s immunity | Same identity; subsequent pings shorter/softer. | No giant sting on every bullet; no false all-damage immunity. |
| AC026 | Surrender | Combat layers exit; clatter and footsteps carry awkwardness. | Reload cannot restore chase music or sniper warnings. |

Full campaign cues, all five earned powers and Touch Grass ultimate are in [audio_cues.json](data/audio_cues.json). Before Form is **six-second invisibility without attacking**; it does not change capsule size. Its sound and restoration must follow that rule.

## 5. Concrete native UE5 implementation

Use a small Blueprint director and native audio for the slice. External middleware and a purchased music integration plugin are not prerequisites.

### A. Create an audio test map and ownership

Create a small test map with a moving listener, one door, a press, an NPC line and two music states. Keep proposed custom assets under Content/NGMI/Audio and the director under Content/NGMI/Systems. Use the repository SFX_/MUS_ prefixes for imported audio; clearly distinguish proposed Blueprint/MetaSound asset names from built-in node names.

A proposed BP_AudioDirector owns state requests, dialogue/duck tokens, current music Audio Component references and the Quartz clock handle. Re-create it once per chapter or explicitly manage a persistent owner; do not accidentally keep both. Store settings and semantic progress, not raw audio-component pointers, in save data. Solo pause should suspend valid playback and clock progress, then resume; death/load should stop obsolete audio and rebuild. Do not mark world score or VO as UI audio just to keep it alive.

### B. Categories and signal routing

Create Sound Classes for Master, Music, Dialogue, GameplayFX, Ambience and UI. Route these into separate corresponding Submixes, then one master path. Use a small shared room-reverb send for world effects; PA processing should not also color close story dialogue. Score remains non-spatial; an in-world music speaker is spatial and treated as diegetic audio.

Sound Classes provide group controls; Submixes combine signals and apply shared effects. A source’s base submix receives its normal output; additional sends are deliberate parallel paths. Check that dry audio is not unintentionally duplicated or reverb returned twice. [Sound Classes](https://dev.epicgames.com/documentation/unreal-engine/sound-classes-in-unreal-engine) · [Submixes](https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-submixes-in-unreal-engine)

For the first implementation, activate one controlled Sound Mix once with **Push Sound Mix Modifier**, then use the documented **Set Sound Mix Class Override** function. Balance its lifetime on shutdown rather than pushing it on every update. The director computes each category’s effective gain from user setting and current authored duck/state. Apply the override with interpolation; keep pitch at its intended value and decide child application explicitly. UI sliders must not bypass or double the mix. [API](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UGameplayStatics/SetSoundMixClassOverride?lang=en-US)

If the team later adopts Audio Modulation, migrate coherently to Control Buses/Control Bus Mixes. Do not unknowingly operate two independent volume systems on the same category. Epic notes that modulation does not inherit the Sound Class reference hierarchy: each class needs its intended buses. [Modulation guide](https://dev.epicgames.com/documentation/unreal-engine/audio-modulation-quick-start-guide?lang=en-US)

### C. MetaSounds for reusable variation and aligned layers

Start with only a few MetaSounds: press detail, randomized impacts, furnace variation, PING family and one music cue family. Input parameters describe meaningful values such as Intensity, Variant or BedGain. Keep references to the Audio Components and use documented parameter setters; Epic’s quick start demonstrates **Set Float Parameter**. Smooth gain changes inside the graph rather than creating clicks. [Quick start](https://dev.epicgames.com/documentation/unreal-engine/metasounds-quick-start?lang=en-US)

For a genuinely aligned original stem set, use fixed-length Bed/Pulse/Danger Wave Players started together inside one MetaSound, retaining their common phase while gains change. This design requires matching exports. It does not apply automatically to unrelated stock tracks or alternate full mixes.

The Wave Player exposes Loop, Loop Start, Loop Duration and sample-timed playback triggers. On Nearly Finished occurs before the file ends and supports scheduling the next variation; On Finished reports completion. One-shot graphs must actually finish, while persistent graphs need explicit stop ownership. [Function reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/metasound-function-nodes-reference-guide-in-unreal-engine)

### D. Quartz for musical boundaries

Use the documented **Create New Clock** and **Play Quantized** functions to schedule prepared music components on a defined clock and musical boundary. Preload the required next cue before its deadline. Keep one clock identity per active score context and clear obsolete requests during transitions. Use short crossfades only where harmony and material permit them. [Quartz overview](https://dev.epicgames.com/documentation/unreal-engine/overview-of-quartz-in-unreal-engine?lang=en-US) · [Create New Clock](https://dev.epicgames.com/documentation/en-us/unreal-engine/BlueprintAPI/QuartzClockHandle/CreateNewClock) · [Play Quantized](https://dev.epicgames.com/documentation/en-us/unreal-engine/BlueprintAPI/Audio/Components/Audio/PlayQuantized)

Quartz schedules ahead on the audio renderer. It does not remove Bluetooth/device latency, display latency or late game-thread callbacks. A Blueprint beat callback is not proof that UI/input judgments are sample-accurate.

L4’s earlier Mog Battles and its genre-switch boss are distinct authored sequences. Keep the canonical hardstyle phase at **170 BPM**. If gameplay timing is tied to a tempo-changing section, define a new clock/grid and a visible count-in at the transition, with input assistance; do not silently move existing hit windows. L7 also needs a visual beat track and calibrated timing. Regular trap damage remains governed by gameplay time, not music playback.

### E. Spatial cues, AI hearing and voice budgets

Attach a mono source to each important object/enemy and tune attenuation from actual level distances. Test the cue behind a door, across a catwalk and at the edge of its valid warning range. Room reverb supports place; it must not wash away the direct warning. A stereo ambience bed should not act as a directional enemy. [Attenuation](https://dev.epicgames.com/documentation/unreal-engine/sound-attenuation-in-unreal-engine?lang=en-US)

Gameplay hearing is explicit. A footstep/throw/door action can create an AI **Report Noise Event** independently of the playback request. Music, UI pings and accessibility settings must not change enemy perception. The optional local mic path remains a separate opt-in gameplay input, with no recording or upload. [AI Perception](https://dev.epicgames.com/documentation/en-us/unreal-engine/ai-perception-in-unreal-engine)

Use Sound Concurrency groups for repeated collisions, Blob layers and ambience. Start by limiting simultaneous optional effects, with separate protection for essential VO, press warning and the hero PING. Max Count, Limit to Owner and resolution rules are documented controls; no numeric total is an established performance budget here. Test stealing, virtualization and restart behavior rather than assuming a high priority can never be culled. [Concurrency](https://dev.epicgames.com/documentation/unreal-engine/sound-concurrency-reference-guide?lang=en-US)

## 6. Loop/stem delivery and import

Keep archival masters outside the public source distribution according to their licenses. For original score, request a master mix, synchronized stems, loop versions, intro/outro/tail files, tempo/meter/key notes, exact loop boundaries and a short implementation sheet.

Use a conservative **48 kHz, 16-bit PCM WAV import master** for the initial UE test; preserve higher-resolution source masters separately. Dither once when reducing bit depth in the audio editor. Epic’s current import documentation describes internal 16-bit conversion and recommends importing 16-bit material because its 24-bit conversion is not dithered. Check the pinned version; importing more bits is not evidence that those bits survive runtime. [Importing audio](https://dev.epicgames.com/documentation/unreal-engine/importing-audio-files?lang=en-US)

For each cue:

1. Check leading silence, DC offset, clicks, channels, polarity, clipping and trailing decay.
2. Confirm tempo, meter, bar count and sample length. All parallel stems must share the same start, length and alignment, including intentional silence.
3. Audition every wrap point repeatedly. A zero crossing alone does not fix a musical phrase or a reverb tail.
4. Keep a separate tail if it is meant to ring after the loop stops. Do not truncate it accidentally or overlap it twice.
5. Preserve mono for useful point sources and stereo for appropriate beds/score; check mono fold-down.
6. Import only the selected files and inspect Sound Wave settings. Compare cooked playback with the source, especially quiet textures and transients.
7. Prime the next required cue early; short critical warnings and dialogue need a tested loading policy. Do not preload entire commercial libraries.
8. Record license ID, original filename, processing/edit notice, cue IDs and implementation owner in the manifest.

For aligned exports, eight bars of 4/4 at 120 BPM last 16 seconds, or 768,000 samples at 48 kHz. This is an example calculation, not NGMI’s tempo requirement. Full mixes may need horizontal transitions; calling them “stems” does not make simultaneous playback safe.

## 7. Acceptance gates

| Gate | Procedure | Passing evidence |
|---|---|---|
| A1 — comprehension | First-time L3 test with normal mix, then music muted. | Player identifies press phase, cage goal, sniper warning and immunity result. |
| A2 — accessibility | Repeat with mono, subtitles/captions, Reduced/Off scares and low effects volume. | Same progression information remains available; no missing required dialogue. |
| A3 — loops | Repeated wraps, every planned entry/exit, slow and rapid state changes. | No clicks, doubled tails, abrupt gain jumps or unintended phase drift. |
| A4 — hysteresis | Enter/leave suspicion and chase boundaries repeatedly; destroy the requester. | State does not chatter; invalid tokens clear; true attack still escalates. |
| A5 — dialogue | Trigger conversation while press, furnace, Blob and music are active. | Essential line and hazard both readable; duck releases after cancellation. |
| A6 — save/retry | Reload before/after gift, PING, surrender, power use and protected scene. | No duplicate story accents, extra music components, stuck silence or false victory. |
| A7 — L4/L7 rhythm | Test different frame rates, wired headphones, speakers and a higher-latency device. | Count-in and calibration/assist work; 170 BPM source phase preserved. |
| A8 — overlap/peaks | Trigger maximum expected event overlap and repeated headshot blocks. | No digital clipping or uncontrolled loudness escalation. Proposed master true-peak headroom: at least 1 dB, measured, not a hearing-safety guarantee. |
| A9 — packaged/cold | First launch and first encounter in Development/Shipping on selected target hardware. | No missing cooked sounds, late first warning, streaming pop or increasing memory/voices on retries. |
| A10 — rights | Reconcile every used file against receipt, source and exact license. | Credits/edit notices complete; no restricted raw assets in public source; streaming claims workflow documented. |

Provide separate music, dialogue, gameplay effects, ambience and UI controls; captions for consequential nonverbal cues; adjustable readable subtitles; and a mono option. Caption what a player can hear, without revealing an enemy location before any audible event. The sincere scene and near-ear whisper must remain intelligible. These choices follow Microsoft’s published audio/caption guidance; they are not a claim of certification. [XAG 105](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/105) · [XAG 104](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104)

Use Audio Insights to inspect actual sources, virtualized sounds, buses and submix levels during PIE and standalone tests. Record machine, engine patch, settings, active cue and measured fault. No audio runtime or performance measurement has been carried out by this research pass. [Audio Insights](https://dev.epicgames.com/documentation/unreal-engine/audio-insights-in-unreal-engine?application_version=5.8)

## 8. Work order and handoff

**First session:** build the routing/test map, original placeholder motif and one complete press warning cycle. **Second:** protect cage speech, implement BONK/PING and clean surrender. **Third:** add the candidate music audition and state hysteresis, then run A1–A6. Use licensed previews or a separately approved pack acquisition for that audition. Make further purchases or commissioning decisions from the demonstrated gaps.

Before commissioning the full score, supply the composer the playable slice, the protected L5 scene, L4’s three canonical genres, the final lift, the finale softening and this cue inventory. Request a small paid test of the L3 family plus the shared clinic motif before quoting all floors. A score minute with three stems is one composition minute but three delivered audio streams; keep those workload measures separate.

Open constraints remain: no audition results, no file-level loop alignment, no engine project/audio implementation from this pass, unknown final target-device mix, unapproved purchases, several team/streaming license details, and no composer quotation. The deliverable makes those decisions concrete without treating them as completed work.

Data companions:

- [14 audio candidates](data/audio_candidates.json)
- [42 cue/events and eight music states](data/audio_cues.json)
- [42 durable primary sources](data/audio_sources.json)
