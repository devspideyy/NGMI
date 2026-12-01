#!/usr/bin/env python3
"""Plan a small NGMI L3 study, or explicitly create a NEW map in Unreal Editor.

Default operation is a standard-library-only dry run. See README.md before apply.
No downloaded assets, gameplay Blueprints, project settings or existing maps change.
"""
from __future__ import annotations

import argparse
import html
import json
import math
import re
from pathlib import Path

DEFAULT_LAYOUT = Path(__file__).with_name('l3_blockout.json')
ID = re.compile(r'^[a-z][a-z0-9_]*$')
LEVEL = re.compile(r'^/Game/NGMI/Levels/Prototypes/L_[A-Za-z0-9_]+$')


def number(value, label, minimum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f'{label}: expected a finite number')
    if minimum is not None and value < minimum:
        raise ValueError(f'{label}: must be >= {minimum}')
    return float(value)


def vector(value, label, count=3, minimum=None):
    if not isinstance(value, list) or len(value) != count:
        raise ValueError(f'{label}: expected {count} numbers')
    return [number(v, label, minimum) for v in value]


def compile_layout(data):
    """Validate dimensions and compile metres to deterministic actor records.

    These checks establish data integrity, not character traversal or visibility.
    """
    if data.get('schema_version') != 1 or data.get('units') != 'metres':
        raise ValueError('Expected schema_version 1 and units metres')
    actors, used = [], set()
    source_ids = set()

    def source(row):
        ident = row.get('id', '')
        if not isinstance(ident, str) or not ID.fullmatch(ident) or ident in source_ids:
            raise ValueError(f'Invalid or duplicate source id: {ident!r}')
        source_ids.add(ident)
        return ident

    def add(ident, kind, location, size=None, **extra):
        if ident in used:
            raise ValueError(f'Duplicate generated actor: {ident}')
        used.add(ident)
        row = {'id': ident, 'kind': kind, 'location_m': vector(location, ident)}
        if size is not None:
            row['size_m'] = vector(size, ident, minimum=0.001)
        row.update(extra)
        actors.append(row)

    floors = data.get('floors', [])
    if not floors:
        raise ValueError('At least one floor is required')
    for row in floors:
        ident = source(row)
        xy = vector(row['center_xy_m'], ident, 2)
        wh = vector(row['size_xy_m'], ident, 2, 0.1)
        z = number(row['floor_z_m'], ident)
        thickness = number(row.get('thickness_m', 0.2), ident, 0.02)
        add(ident, 'box', xy + [z - thickness / 2], wh + [thickness], group='Floors')

    for row in data.get('walls', []):
        ident = source(row)
        start = vector(row['start_m'], ident)
        axis = row['axis']
        if axis not in ('x', 'y'):
            raise ValueError(f'{ident}: wall axis must be x or y')
        dim = 0 if axis == 'x' else 1
        length = number(row['length_m'], ident, 0.1)
        height = number(row['height_m'], ident, 0.1)
        width = number(row.get('thickness_m', 0.2), ident, 0.02)
        openings = []
        for gap in row.get('openings', []):
            center = number(gap['offset_m'], ident, 0)
            span = number(gap['width_m'], ident, 0.1)
            bottom = number(gap.get('bottom_m', 0), ident, 0)
            top = bottom + number(gap['height_m'], ident, 0.1)
            left, right = center - span / 2, center + span / 2
            if left < 0 or right > length or top > height:
                raise ValueError(f'{ident}: opening outside wall bounds')
            openings.append((left, right, bottom, top))
        openings.sort()
        previous = 0.0

        def piece(index, a, b, base, h):
            if b - a < 0.00001 or h < 0.00001:
                return
            loc = start.copy()
            loc[dim] += (a + b) / 2
            loc[2] += base + h / 2
            size = [width, width, h]
            size[dim] = b - a
            add(f'{ident}_{index}', 'box', loc, size, group='Walls')

        for i, (left, right, bottom, top) in enumerate(openings):
            if left < previous:
                raise ValueError(f'{ident}: overlapping openings')
            piece(f'side_{i}', previous, left, 0, height)
            piece(f'sill_{i}', left, right, 0, bottom)
            piece(f'lintel_{i}', left, right, top, height - top)
            previous = right
        piece('end', previous, length, 0, height)

    for row in data.get('stairs', []):
        ident = source(row)
        start = vector(row['origin_m'], ident)
        rise = number(row['rise_m'], ident, 0.1)
        width = number(row['width_m'], ident, 0.8)
        tread = number(row['tread_m'], ident, 0.1)
        count = row['risers']
        direction = row['direction_y']
        if isinstance(count, bool) or not isinstance(count, int) or not 2 <= count <= 64:
            raise ValueError(f'{ident}: risers must be an integer from 2 to 64')
        if isinstance(direction, bool) or direction not in (-1, 1):
            raise ValueError(f'{ident}: direction_y must be -1 or 1')
        if rise / count > 0.25:
            raise ValueError(f'{ident}: prototype riser exceeds 25 cm')
        for i in range(1, count):
            h = rise * i / count
            loc = [start[0], start[1] + direction * (i - 0.5) * tread, start[2] + h / 2]
            add(f'{ident}_{i:02d}', 'box', loc, [width, tread, h], group='Stairs')

    for row in data.get('props', []):
        ident = source(row)
        add(ident, 'box', row['location_m'], row['size_m'], group='Placeholders')

    for row in data.get('lights', []):
        ident = source(row)
        color = vector(row['linear_color'], ident)
        if any(v < 0 or v > 1 for v in color):
            raise ValueError(f'{ident}: light color must be linear RGB in [0, 1]')
        add(ident, 'light', row['location_m'], group='PreviewLights', color=color,
            lumens=number(row['lumens'], ident, 0), radius_m=number(row['radius_m'], ident, 0.1))

    for row in data.get('markers', []):
        ident = source(row)
        add(ident, 'marker', row['location_m'], group='EventMarkers', note=row.get('note', ''))

    start = data['player_start']
    add('player_start', 'start', start['location_m'], group='Entry',
        yaw_degrees=number(start.get('yaw_degrees', 90), 'player_start'))
    if len(actors) > 500:
        raise ValueError('This small study is limited to 500 actors')
    return actors


def apply_to_editor(actors, level_path):
    """Create only a new prototype map. Import unreal only on explicit request."""
    if not LEVEL.fullmatch(level_path):
        raise ValueError('Use a new /Game/NGMI/Levels/Prototypes/L_Name package path')
    import unreal  # Available only inside Unreal Editor with Python enabled.

    levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if levels.is_in_play_in_editor():
        raise RuntimeError('Stop Play In Editor before generating the study')
    dirty = list(unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages())
    dirty += list(unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages())
    if dirty:
        raise RuntimeError('Save or discard existing unsaved work before generating a new map')
    content_dir = Path(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_content_dir()))
    package_file = content_dir / level_path.removeprefix('/Game/')
    for extension in ('.umap', '.uasset'):
        if package_file.with_suffix(extension).exists():
            raise RuntimeError(f'Refusing to overwrite existing package file: {level_path}')
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    if registry.is_loading_assets():
        raise RuntimeError('Wait for initial asset discovery to finish before generating a map')
    if registry.get_assets_by_package_name(level_path, include_only_on_disk_assets=False,
                                          skip_ar_filtered_assets=False):
        raise RuntimeError(f'Refusing to overwrite existing package: {level_path}')
    cube = unreal.load_asset('/Engine/BasicShapes/Cube.Cube')
    if cube is None:
        raise RuntimeError('Engine BasicShapes/Cube is missing; no map was created')
    bounds = cube.get_bounds().box_extent
    side_cm = [bounds.x * 2, bounds.y * 2, bounds.z * 2]
    if any(s <= 0 for s in side_cm):
        raise RuntimeError('Cube has invalid bounds; no map was created')
    editor = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    if not levels.new_level(level_path, is_partitioned_world=False):
        raise RuntimeError('Unreal could not create the new map')

    # The destination did not exist. On failure leave it for inspection; do not
    # silently delete content or pretend the operation was transactionally undone.
    created = []
    try:
        for row in actors:
            loc = unreal.Vector(*(v * 100 for v in row['location_m']))
            rotation = unreal.Rotator(0, row.get('yaw_degrees', 0), 0)
            if row['kind'] == 'box':
                actor = editor.spawn_actor_from_object(cube, loc, rotation)
                if actor is None:
                    raise RuntimeError(f"Failed to spawn {row['id']}")
                actor.set_actor_scale3d(unreal.Vector(*(
                    row['size_m'][i] * 100 / side_cm[i] for i in range(3))))
                component = actor.get_component_by_class(unreal.StaticMeshComponent)
                component.set_collision_profile_name('BlockAll')
            else:
                actor_type = {'light': unreal.PointLight, 'marker': unreal.TargetPoint,
                              'start': unreal.PlayerStart}[row['kind']]
                actor = editor.spawn_actor_from_class(actor_type, loc, rotation)
                if actor is None:
                    raise RuntimeError(f"Failed to spawn {row['id']}")
                if row['kind'] == 'light':
                    component = actor.get_component_by_class(unreal.PointLightComponent)
                    component.set_mobility(unreal.ComponentMobility.MOVABLE)
                    component.set_intensity_units(unreal.LightUnits.LUMENS)
                    component.set_intensity(row['lumens'])
                    component.set_light_color(unreal.LinearColor(*row['color'], 1.0))
                    component.set_attenuation_radius(row['radius_m'] * 100)
            actor.set_actor_label('NGMI_' + row['id'])
            actor.set_folder_path('NGMI_Blockout/' + row['group'])
            actor.set_editor_property('tags', ['NGMI_L3_Prototype', row['id']])
            created.append(actor)
        if not levels.save_current_level():
            raise RuntimeError('Actors created but Unreal could not save the new map')
    except Exception:
        unreal.log_error(f'NGMI build stopped after {len(created)} actors. Inspect {level_path}; '
                         'a partial new map may exist. Existing maps were not edited.')
        raise
    unreal.log(f'NGMI created {len(created)} prototype actors in {level_path}. Gameplay is not implemented.')
    return len(created)


def render_svg(data, actors):
    """A north-up drawing of the exact authored data, not an Unreal screenshot."""
    scale, left, top = 15, 245, 650
    def xy(x, y):
        return left + x * scale, top - y * scale
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="900" viewBox="0 0 1040 900">',
             '<rect width="1040" height="900" fill="#101b18"/>',
             '<style>text{font-family:Arial,sans-serif;fill:#e6ece8}.small{font-size:12px}.label{font-size:13px;font-weight:bold}</style>',
             '<text x="35" y="38" font-size="26" font-weight="bold">NGMI / L3 spatial study</text>',
             '<text x="35" y="62" class="small">Open roof / metres / +Y north / generated from l3_blockout.json / untested in Unreal</text>']
    for f in data['floors']:
        cx, cy = f['center_xy_m']; w, h = f['size_xy_m']
        x, y = xy(cx - w / 2, cy + h / 2)
        fill = '#2c5341' if f['floor_z_m'] == 0 else '#5b5036'
        parts.append(f'<rect x="{x}" y="{y}" width="{w*scale}" height="{h*scale}" fill="{fill}" stroke="#719384"/>')
    for a in actors:
        if (a['kind'] != 'box' or a['group'] == 'Floors' or '_lintel_' in a['id']
                or a['id'] in ('overlook_foundation_end', 'arena_north_sill_0')):
            continue
        cx, cy, cz = a['location_m']; w, h, d = a['size_m']
        x, y = xy(cx - w/2, cy + h/2)
        color = {'Walls':'#bfd1c6','Stairs':'#ba9a62','Placeholders':'#a16c4d'}[a['group']]
        overhead = a['group'] == 'Placeholders' and cz - d/2 > 2.5
        fill = 'none' if overhead else color
        stroke = color if overhead else '#101b18'
        parts.append(f'<rect x="{x}" y="{y}" width="{max(w*scale,1)}" height="{max(h*scale,1)}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
    for route in data.get('diagram_routes', []):
        pts = ' '.join(f'{xy(*p)[0]},{xy(*p)[1]}' for p in route['points_xy_m'])
        parts.append(f'<polyline points="{pts}" fill="none" stroke="{route["color"]}" stroke-width="3" stroke-dasharray="5,4"/>')
    for label in data.get('diagram_labels', []):
        x, y = xy(*label['at_xy_m'])
        parts.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#e3ebe6"/><text x="{x}" y="{y+4}" text-anchor="middle" style="fill:#101b18;font-size:11px;font-weight:bold">{html.escape(label["key"])}</text>')
    x, y = xy(*data['player_start']['location_m'][:2])
    parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#67ed9a"/>')
    for i, label in enumerate(data.get('diagram_labels', [])):
        y = 124 + i * 39
        parts.append(f'<text x="520" y="{y}" class="label">{html.escape(label["key"]+"  "+label["title"])}</text>')
        parts.append(f'<text x="545" y="{y+17}" class="small">{html.escape(label["detail"])}</text>')
    parts += ['<text x="520" y="610" class="label">Read the study</text>',
              '<text x="520" y="636" class="small">Green rooms: ground floor. Amber: +3 m platforms.</text>',
              '<text x="520" y="658" class="small">Cyan: first route. Gold: rescue return and practice route.</text>',
              '<text x="520" y="680" class="small">White edges: walls/rails. Brown: placeholder objects.</text>',
              '<text x="520" y="716" class="small">Markers describe future gates; all openings are passable.</text>',
              '<text x="520" y="738" class="small">No hazards, AI, doors, save logic, VO or music are built.</text>',
              '<text x="520" y="760" class="small">Arrows and routes are proposals, not collision proof.</text>',
              '<text x="35" y="862" class="small">12-15 minute slice is a future playtest target; this drawing does not establish runtime.</text>', '</svg>']
    return '\n'.join(parts) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--layout', type=Path, default=DEFAULT_LAYOUT)
    parser.add_argument('--plan-out', type=Path)
    parser.add_argument('--svg-out', type=Path)
    parser.add_argument('--apply', action='store_true', help='Explicitly create a new map inside Unreal Editor')
    parser.add_argument('--level-path', default='/Game/NGMI/Levels/Prototypes/L_L3_Study_01')
    args = parser.parse_args(argv)
    data = json.loads(args.layout.read_text(encoding='utf-8'))
    actors = compile_layout(data)
    report = {'schema_version': 1, 'layout': args.layout.name, 'actor_count': len(actors),
              'counts_by_kind': {k: sum(a['kind'] == k for a in actors) for k in ('box','light','marker','start')},
              'unreal_execution': False, 'actors': actors}
    if args.apply:
        apply_to_editor(actors, args.level_path)
        report['unreal_execution'] = True
        report['created_level'] = args.level_path
    if args.plan_out:
        args.plan_out.parent.mkdir(parents=True, exist_ok=True)
        args.plan_out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    if args.svg_out:
        args.svg_out.parent.mkdir(parents=True, exist_ok=True)
        args.svg_out.write_text(render_svg(data, actors), encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k != 'actors'}, indent=2))
    return report


if __name__ == '__main__':
    main()
