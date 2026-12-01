# NGMI: art, assets, sound and UE5 production continuation

**Research date: 1 December 2026. Status: review proposal and editor-tool prototype.**

This extends the [27 November campaign and production plan](../2026-11-27/README.md). The working target remains a **180-minute authored first-person horror-comedy**: a frightening institution, environmental puzzles, sound/observation stealth, defensive powers, and short action set pieces. The existing eight floors, fictional cast, green clinic identity and L3 first milestone remain the foundation. These documents do not amend the owner's locked decisions; D6 still says two hours until an approved replacement is recorded.

## Repository check

At the start of this 1 December continuation, `main` was still `8981bcd8c43a10903762e959bbad90ea1e311819`; the latest story/prop snapshot was still `16b37cb74df664ba6950c3f612684579785674ca`. [PR #3](https://github.com/devspideyy/NGMI/pull/3) was open and mergeable at `7a33b434d069fa5c1a575b0eb9f80add9c11b6c4`, with one completed automated review summary on that original commit and no human review requests. That earlier review does not cover this continuation. The inspected owner trees contain design documents, a browser preview and prop exports, but no `.uproject`, `.umap` or gameplay implementation. See [the recorded starting snapshot](data/repository_snapshot.json).

The expanded story and prop branches have not been merged into this branch. Their exact existing filenames are design references, not assumptions that assets are already installed in Unreal. Before using the editor tool, create the Blueprint First Person project described in the main README and adopt the desired prop branch through the team's normal review process.

## Read and build in this order

1. [Art and atmosphere](ART_ATMOSPHERE.md): clinic identity, material history, floor recipes, staging and shot requirements.
2. [Asset decisions](ASSET_DECISIONS.md): incremental candidates, precise gaps, reuse/build choices and acquisition gates. This supplements the existing 49 candidates.
3. [Audio and music](AUDIO_MUSIC.md): candidate tracks/packs, original score brief, cue priorities and native UE implementation.
4. [UE5 development](UE5_DEVELOPMENT.md): engine baseline, L3 construction, material/import workflow, gameplay contracts and acceptance order.
5. [Editor tooling](../../../tools/ue5/README.md): an editable JSON layout, deterministic dry run, matching floor plan, and a script to create a new prototype map in Unreal Editor.
6. [Verification record](VALIDATION.md): completed checks, evidence limits and the remaining production gates.

The JSON registers in `data/` are editable research/source data. They are not Unreal DataTable imports or production assets. Candidate rows distinguish publisher claims and proposed uses from observed results; no purchase, audition, import or runtime benchmark is claimed unless a row explicitly records that evidence.

## Concrete handoff

| Area | Deliverable | How to use it |
|---|---|---|
| Art and atmosphere | Eight floor recipes and 24 shot/room review briefs | Choose a floor's material history, silhouette, landmark, lighting and readable gameplay cues before dressing it |
| New asset research | 16 candidates, A50-A65; 11 explicitly free, four unknown prices, one displayed paid price | Start with named gaps and acceptance checks; keep unknown costs separate from free listings |
| Music and sound | 14 candidate records, including one earlier-source reuse; 42 cue events | Audition prototype material, commission the game's signature motifs, and connect cues to authoritative gameplay state |
| L3 construction | 131-record editor plan and matching SVG | Inspect the dry plan, then create a new prototype map in the agreed Unreal project |
| Build acceptance | Seven ordered gates, G0-G6 | Prove packaging, traversal, hazard readability, persistence and the squad payoff before expanding the campaign |

Editable data: [floor art](data/floor_art.json), [shot list](data/shot_list.json), [asset candidates](data/asset_candidates.json), [audio candidates](data/audio_candidates.json), and [audio cues](data/audio_cues.json). Publisher/technical evidence is recorded in the [art](data/art_sources.json), [asset](data/asset_sources.json), [audio](data/audio_sources.json) and [UE5](data/ue5_sources.json) source manifests.

## Production recommendation

Use the existing original L3 props and four CC0 surface candidates to establish a small repeatable material kit. Build the architecture around measured gameplay needs. Spend the next production effort on a readable press encounter, the rescue, one reliable enemy rig, the Bone Smash payoff and a sound mix in which warnings remain clear. Approve additional packs only when the blockout exposes a named gap.

The first additional asset auditions are **A50 industrial architecture, A56 leak decals and A57 IES profiles**. Their recorded prices are free; none is acquired or imported by this PR. The proposed new paid-asset spend for the first greybox is **$0**. Music purchases can wait for an audition against the actual press/rescue/squad recording. This is a starting sequence, not a cost estimate for the full game.

The editor scaffold is an **open-roof spatial study**, not a finished level or a 12-minute game. It places simple geometry, lights and named event markers; it does not implement doors, hazards, AI, saves, powers, dialogue or audio. Its Python planning and data can be checked in this environment. Unreal execution, traversal, collision, rendering, packaging and playtime must still be verified on the team's machine.
