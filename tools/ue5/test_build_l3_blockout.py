"""Data and non-destructive editor preflight checks; no Unreal execution."""
import copy
import json
import sys
import types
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
    def fake_unreal(self, *, playing=False, dirty=False, existing=False):
        levels = types.SimpleNamespace(is_in_play_in_editor=lambda: playing,new_level=Mock())
        module = types.SimpleNamespace(
            LevelEditorSubsystem=object(),get_editor_subsystem=lambda unused: levels,
            EditorLoadingAndSavingUtils=types.SimpleNamespace(
                get_dirty_map_packages=lambda: ['unsaved-map'] if dirty else [],
                get_dirty_content_packages=lambda: []),
            EditorAssetLibrary=types.SimpleNamespace(does_asset_exist=lambda path: existing))
        return module, levels

    def test_existing_map_is_never_overwritten(self):
        unreal, levels = self.fake_unreal(existing=True)
        with patch.dict(sys.modules, unreal=unreal), self.assertRaisesRegex(RuntimeError,'overwrite'):
            builder.apply_to_editor([], '/Game/NGMI/Levels/Prototypes/L_Existing')
        levels.new_level.assert_not_called()

    def test_unsaved_work_and_play_in_editor_block_creation(self):
        for kwargs in ({'dirty':True},{'playing':True}):
            with self.subTest(kwargs=kwargs):
                unreal, levels = self.fake_unreal(**kwargs)
                with patch.dict(sys.modules, unreal=unreal), self.assertRaises(RuntimeError):
                    builder.apply_to_editor([], '/Game/NGMI/Levels/Prototypes/L_Study')
                levels.new_level.assert_not_called()

    def test_destination_is_scoped_to_new_prototype_maps(self):
        for path in ('/Game/Existing','/Game/NGMI/Levels/Prototypes/../L_Other','/Engine/L_Study'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                builder.apply_to_editor([], path)


if __name__ == '__main__':
    unittest.main()
