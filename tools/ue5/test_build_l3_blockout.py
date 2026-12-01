"""Data and non-destructive editor preflight checks; no Unreal execution."""
import copy
import contextlib
import io
import json
import sys
import types
import tempfile
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

import build_l3_blockout as builder


class LayoutChecks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(builder.DEFAULT_LAYOUT.read_text())

    def test_compiles_repeatably_with_unique_actor_ids(self):
        first = builder.compile_layout(self.data)
        self.assertEqual(first, builder.compile_layout(self.data))
        self.assertEqual(len(first), len({a['id'] for a in first}))
        self.assertEqual(sum(a['kind'] == 'start' for a in first), 1)

    def test_raised_exit_has_solid_wall_below_door(self):
        actors = {a['id']: a for a in builder.compile_layout(self.data)}
        sill = actors['arena_north_sill_0']
        self.assertEqual(sill['location_m'][2] + sill['size_m'][2]/2, 3)
        exit_floor = actors['exit_airlock']
        self.assertAlmostEqual(exit_floor['location_m'][2] + exit_floor['size_m'][2]/2, 3)

    def test_stairs_meet_upper_landing_with_one_riser(self):
        actors = {a['id']: a for a in builder.compile_layout(self.data)}
        last = actors['arena_stairs_15']
        self.assertAlmostEqual(3 - (last['location_m'][2] + last['size_m'][2]/2), 3/16)
        self.assertAlmostEqual(last['location_m'][1] + last['size_m'][1]/2, 29)

    def test_exit_beacon_sample_ray_clears_proxy_solids(self):
        actors = builder.compile_layout(self.data)
        target = next(a['location_m'] for a in actors if a['id'] == 'exit_beacon')
        start = [5, 24, 1.65]  # One authored pre-encounter sample, not an engine visibility test.
        hits = []
        for actor in actors:
            if actor['kind'] != 'box':
                continue
            near, far = 0.0, 1.0
            for axis in range(3):
                lo = actor['location_m'][axis] - actor['size_m'][axis]/2
                hi = actor['location_m'][axis] + actor['size_m'][axis]/2
                delta = target[axis] - start[axis]
                if abs(delta) < 1e-9:
                    if not lo <= start[axis] <= hi:
                        far = -1
                        break
                else:
                    a, b = sorted(((lo-start[axis])/delta, (hi-start[axis])/delta))
                    near, far = max(near, a), min(far, b)
            if near <= far:
                hits.append(actor['id'])
        self.assertEqual(hits, [])

    def test_rejects_duplicate_and_nonfinite_data(self):
        invalid = copy.deepcopy(self.data)
        invalid['floors'].append(copy.deepcopy(invalid['floors'][0]))
        with self.assertRaises(ValueError):
            builder.compile_layout(invalid)
        invalid = copy.deepcopy(self.data)
        invalid['floors'][0]['floor_z_m'] = float('nan')
        with self.assertRaises(ValueError):
            builder.compile_layout(invalid)

    def test_rejects_invalid_or_overlapping_openings(self):
        for gaps in ([dict(offset_m=1,width_m=10,height_m=2)],
                     [dict(offset_m=2,width_m=3,height_m=2),dict(offset_m=3,width_m=3,height_m=2)]):
            with self.subTest(gaps=gaps):
                invalid = copy.deepcopy(self.data)
                invalid['walls'][0]['openings'] = gaps
                with self.assertRaises(ValueError):
                    builder.compile_layout(invalid)

    def test_rejects_nonpositive_scale_and_excessive_step(self):
        invalid = copy.deepcopy(self.data)
        invalid['props'][0]['size_m'][0] = 0
        with self.assertRaises(ValueError):
            builder.compile_layout(invalid)
        invalid = copy.deepcopy(self.data)
        invalid['stairs'][0]['risers'] = 2
        with self.assertRaises(ValueError):
            builder.compile_layout(invalid)


class EditorPreflightChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.content_dir = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def fake_unreal(self, *, playing=False, dirty=False, existing=False, loading=False):
        levels = types.SimpleNamespace(is_in_play_in_editor=lambda: playing,new_level=Mock())
        module = types.SimpleNamespace(
            LevelEditorSubsystem=object(),get_editor_subsystem=lambda unused: levels,
            EditorLoadingAndSavingUtils=types.SimpleNamespace(
                get_dirty_map_packages=lambda: ['unsaved-map'] if dirty else [],
                get_dirty_content_packages=lambda: []),
            Paths=types.SimpleNamespace(project_content_dir=lambda: str(self.content_dir),
                                        convert_relative_path_to_full=lambda p: p),
            AssetRegistryHelpers=types.SimpleNamespace(get_asset_registry=lambda: types.SimpleNamespace(
                is_loading_assets=lambda: loading,
                get_assets_by_package_name=lambda *a, **k: ['world-package'] if existing else [])))
        return module, levels

    def test_registered_package_blocks_map_creation(self):
        unreal, levels = self.fake_unreal(existing=True)
        with patch.dict(sys.modules, unreal=unreal), self.assertRaisesRegex(RuntimeError,'overwrite'):
            builder.apply_to_editor([], '/Game/NGMI/Levels/Prototypes/L_Existing')
        levels.new_level.assert_not_called()

    def test_unsaved_work_and_play_in_editor_block_creation(self):
        for kwargs in ({'dirty':True},{'playing':True},{'loading':True}):
            with self.subTest(kwargs=kwargs):
                unreal, levels = self.fake_unreal(**kwargs)
                with patch.dict(sys.modules, unreal=unreal), self.assertRaises(RuntimeError):
                    builder.apply_to_editor([], '/Game/NGMI/Levels/Prototypes/L_Study')
                levels.new_level.assert_not_called()

    def test_unregistered_map_file_is_preserved(self):
        path = self.content_dir / 'NGMI/Levels/Prototypes/L_DiskMap.umap'
        path.parent.mkdir(parents=True)
        path.write_bytes(b'existing map sentinel')
        unreal, levels = self.fake_unreal()
        with patch.dict(sys.modules, unreal=unreal), self.assertRaisesRegex(RuntimeError, 'package file'):
            builder.apply_to_editor([], '/Game/NGMI/Levels/Prototypes/L_DiskMap')
        levels.new_level.assert_not_called()
        self.assertEqual(path.read_bytes(), b'existing map sentinel')

    def test_successful_apply_writes_execution_result_after_creation(self):
        output = self.content_dir / 'result.json'
        with patch.object(builder, 'apply_to_editor', return_value=131) as apply, contextlib.redirect_stdout(io.StringIO()):
            result = builder.main(['--apply', '--plan-out', str(output)])
        saved = json.loads(output.read_text())
        self.assertTrue(result['unreal_execution'])
        self.assertTrue(saved['unreal_execution'])
        self.assertEqual(saved['created_level'], '/Game/NGMI/Levels/Prototypes/L_L3_Study_01')
        apply.assert_called_once()

    def test_destination_is_scoped_to_new_prototype_maps(self):
        for path in ('/Game/Existing','/Game/NGMI/Levels/Prototypes/../L_Other','/Engine/L_Study'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                builder.apply_to_editor([], path)


if __name__ == '__main__':
    unittest.main()
