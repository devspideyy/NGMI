# Verification record

**Checked 1 December 2026.** This records the evidence available for this research continuation and the editor starter. It does not certify an Unreal build or an asset acquisition.

## Editor starter

Run from the repository root:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/ue5 -p 'test_*.py' -v
python3 tools/ue5/build_l3_blockout.py --plan-out /tmp/ngmi_l3_plan.json --svg-out /tmp/ngmi_l3_plan.svg
```

The final local run passed **12 tests**. The dry plan contains **131 actors: 107 geometry boxes, seven lights, 16 event markers and one PlayerStart**, and reports `unreal_execution: false`.

| Verification | Observed result | Scope of evidence |
|---|---|---|
| Deterministic actor plan | Pass | Repeated planning gives the same unique actor records and one start |
| Layout validation | Pass | Rejects duplicate IDs, nonfinite numbers, invalid dimensions, overlapping/invalid openings and excessive stair rise |
| Raised route geometry | Pass | Exit sill supports its elevated doorway; stair treads finish one ordinary riser below each landing |
| Exit cue sample | Pass | One authored segment from an arena viewing position clears proxy boxes; this is not a whole-route visibility test |
| Destination scope | Pass | Only new versioned prototype map paths are accepted |
| Existing work guards | Pass with mocked editor APIs and real temporary files | Existing registry packages, unregistered map files, dirty content/maps, PIE and initial registry scanning block map creation |
| Successful apply report | Pass with mocked apply | The written report records success only after the mocked apply completes |
| Drawing regeneration | Exact match | The checked-in SVG is byte-identical to regeneration from the final JSON |
| Drawing review | Visually inspected | Rendered SVG shows the entry, press, hanging-cage bay, return route, practice area, arena, upper catwalk and exit without clipped labels |

An independent code review identified an unnecessary plugin dependency, an obscured exit cue, stale apply-report metadata and an insufficient destination-existence check. The code and documentation were corrected and the bounded follow-up review found no remaining blocker within the stated prototype scope. This review is separate from the older automated GitHub review on the original November research commit.

The editor adapter has **not run against Unreal**. Mocked APIs cannot establish that actor spawning, component properties, package saving or collision behave correctly in the installed engine. G0-G6 in [UE5_DEVELOPMENT.md](UE5_DEVELOPMENT.md) remain the required production sequence. A partially generated new map can remain after an engine-side failure; no transactional rollback is promised.

## Research evidence

The [repository snapshot](data/repository_snapshot.json) records the owner branch commits inspected. Newer story and prop branches are referenced by immutable URLs; they are not merged into this research branch. The eight-floor campaign proposal totals **180 minutes: 161 in floors, eight for arrival, seven for elevator transitions and four for the ending/coda**. These are planning budgets, not observed playtimes.

The art handoff contains **eight floor records, 24 unique review-view IDs, 20 durable source records and 16 scoped art tasks**. Its floor minutes match the campaign budget. The art review matched all **62 distinct referenced `SM_` prop names** to the inspected manifest. These names identify existing export candidates; they do not prove imported mesh, collision, material or animation readiness. The review views reuse existing scenes and do not add rooms or campaign time.

The asset register has **16 unique new candidates, A50-A65**. Their URLs are distinct and absent from the earlier 49-row register. All existing-register references resolve. The price evidence contains **11 explicitly free listings, four unknown amounts and one displayed US$13.99 amount**. Unknown amounts remain `null`; no discounted checkout price is assumed. An independent consistency review found the register, source manifest, asset guide and initial material recommendations aligned.

Thirty-one explicit dialogue/scare/ad identifiers in the audio cue register were checked against the recorded source script; all were present. This checks literal IDs rather than every member of abbreviated ranges. Source-specific story direction was also checked for the L3 cage above the furnace, L4's 170 BPM hardstyle phase, the Before Photo pause and the final elevator's static followed by silence.

The completed audio handoff has **14 candidate records, including one prior-source reuse, 42 cue events and eight defined director states**. Every requested director state resolves; narrative direction, state requests and audio actions are separate fields. Referenced audio and art source IDs resolve. All **10 research JSON files** parse without nonfinite constants, and all **47 relative Markdown links** in the new guides, tooling guide and updated prior index resolve to files. The final text check found no trailing whitespace or opaque web-tool references. These are data and local-link checks, not a claim that every external URL will remain available.

The new asset and audio candidates were researched from publisher/creator pages and official documentation. None was purchased, downloaded, auditioned, imported or benchmarked during this continuation. Free price labels are not project-specific license records. Listing descriptions and advertised compatibility are evidence about the listing, not proof of runtime suitability.

## Remaining production evidence

The following must be recorded on the team's Unreal installation before expanding the slice:

- Exact stable engine patch and successful packaging of the unchanged First Person template.
- Explicit starter execution in a new map, followed by collision, stair, camera, fall and route inspection with keyboard and controller.
- Correct import scale, pivots, materials, collision and moving-part separation for the selected original props and any acquired candidates.
- Readable press and sniper warnings at supported graphics/audio settings; the mirror cannot be the only sniper tell.
- Rescue, power, shortcut and checkpoint behavior through death, load and repeated interaction.
- Music loop/transition audition, dialogue priority, mono checks, subtitle/caption equivalence and bounded peak levels.
- Packaged first-play timing, confusion/retry observations and frame-time/memory captures on the agreed hardware.

No frame rate, three-hour completion time, music quality, final asset compatibility or packaged-game readiness is claimed by this PR.
