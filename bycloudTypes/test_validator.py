"""Failure-oriented tests for the optional plan checker; no API calls or rendering."""
import copy
import json
import tempfile
import unittest
import subprocess
import sys
from pathlib import Path

from validate_plan import validate

ROOT = Path(__file__).parent / 'examples'


class PlanChecks(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / 'agent_completion.json').read_text(encoding='utf-8'))

    def fails_with(self, phrase):
        report = validate(self.plan)
        self.assertFalse(report['structural_valid'], report)
        self.assertTrue(any(phrase in e for e in report['errors']), report)

    def test_three_planning_fixtures(self):
        for filename in ('agent_completion.json', 'cost.json', 'no_meme.json'):
            with self.subTest(filename=filename):
                p = json.loads((ROOT / filename).read_text(encoding='utf-8'))
                r = validate(p)
                self.assertTrue(r['structural_valid'], r)
                self.assertTrue(r['assembly_blockers'])

    def test_stale_narration_invalidates_cues(self):
        self.plan['scenes'][0]['narration'] += ' Script changed.'
        self.fails_with('stale narration')

    def test_missing_anchor(self):
        self.plan['scenes'][0]['memes'][0]['cue']['quote'] = 'Words not spoken.'
        self.fails_with('anchor quote')

    def test_ambiguous_anchor_occurrence(self):
        self.plan['scenes'][0]['memes'][0]['cue']['occurrence'] = 2
        self.fails_with('anchor quote')

    def test_reaction_exceeds_scene(self):
        self.plan['scenes'][0]['memes'][0]['cue']['frames'] = 500
        self.fails_with('out of scene bounds')

    def test_paused_reaction_has_no_hold(self):
        self.plan['scenes'][0]['pause_windows'] = []
        self.fails_with('matching pause window')

    def test_reaction_precedes_measured_anchor(self):
        self.plan['scenes'][0]['voice'] = {'status':'measured', 'frames':150}
        self.plan['scenes'][0]['memes'][0]['cue']['measured_anchor_frame'] = 160
        self.fails_with('starts before')

    def test_measured_voice_overflows(self):
        self.plan['scenes'][0]['voice'] = {'status':'measured', 'frames':220}
        self.fails_with('voice plus planned pauses')

    def test_missing_asset(self):
        self.plan['scenes'][0]['visual_asset_id'] = 'MISSING'
        self.fails_with('missing visual asset')

    def test_missing_creation_job(self):
        self.plan['jobs'] = self.plan['jobs'][1:]
        self.fails_with('no creation job')

    def test_duplicate_scene_id(self):
        self.plan['scenes'][1]['id'] = 'S01'
        self.fails_with('duplicate id')

    def test_dependency_cycle(self):
        self.plan['jobs'][6]['input_asset_ids'] = ['AS03']
        self.fails_with('cyclic input dependency')

    def test_fallback_cycle(self):
        self.plan['assets'][0]['fallback_id'] = 'AS02'
        self.plan['assets'][1]['fallback_id'] = 'AS01'
        self.fails_with('cyclic fallback')

    def test_unavailable_provider(self):
        self.plan['tools']['runway'] = 'unavailable'
        self.fails_with('selected tool unavailable')

    def test_generation_over_budget(self):
        self.plan['max_generated_clips'] = 0
        self.fails_with('exceed cap')

    def test_missing_motion_prompt(self):
        del self.plan['jobs'][2]['motion_prompt']
        self.fails_with('motion prompt required')

    def test_unsupported_factual_claim(self):
        self.plan['claims'][0]['kind'] = 'factual'
        self.fails_with('opened primary source')

    def test_search_snippet_not_primary_verification(self):
        self.plan['claims'][0].update(kind='factual', source_ids=['SRC01'])
        self.plan['sources'] = [{'id':'SRC01','url':'https://example.org/paper','kind':'primary','verification':'search_only'}]
        self.fails_with('opened primary source')

    def test_malformed_fps(self):
        self.plan['fps'] = True
        self.fails_with('positive integer')

    def test_broken_timeline(self):
        self.plan['target_frames'] += 1
        self.fails_with('do not sum')

    def test_unearned_reviewed_status(self):
        self.plan['stage'] = 'rough_cut_reviewed'
        self.fails_with('assembly blockers')

    def test_malformed_dependency_array(self):
        self.plan['jobs'][0]['input_asset_ids'] = [{}]
        self.fails_with('invalid input_asset_ids')

    def test_file_path_cannot_escape_project(self):
        self.plan['assets'][0]['path'] = '../outside.mp4'
        with tempfile.TemporaryDirectory() as folder:
            report = validate(self.plan, Path(folder))
        self.assertTrue(any('escapes' in e for e in report['errors']))

    def test_none_is_a_valid_editorial_decision(self):
        p = json.loads((ROOT / 'no_meme.json').read_text(encoding='utf-8'))
        self.assertTrue(all(not s['memes'] for s in p['scenes']))
        self.assertTrue(validate(p)['structural_valid'])

    def test_image_to_video_needs_first_frame_asset(self):
        self.plan['jobs'][2]['input_asset_ids'] = []
        self.fails_with('first-frame input asset')

    def test_overlapping_meme_cues(self):
        self.plan['scenes'][0]['memes'].append(copy.deepcopy(self.plan['scenes'][0]['memes'][0]))
        self.fails_with('overlapping meme cues')

    def test_missing_production_mode(self):
        del self.plan['jobs'][0]['mode']
        self.fails_with('production mode required')

    def test_absolute_media_path_is_not_portable(self):
        with tempfile.TemporaryDirectory() as folder:
            self.plan['assets'][0]['path'] = str(Path(folder) / 'asset.mp4')
            report = validate(self.plan, Path(folder))
        self.assertTrue(any('must be relative' in e for e in report['errors']))

    def test_nonempty_narration_cannot_have_zero_measured_frames(self):
        self.plan['scenes'][0]['voice'] = {'status':'measured', 'frames':0}
        self.fails_with('valid frame count')

    def test_opened_context_requires_reference_url(self):
        ref = self.plan['scenes'][0]['memes'][0]['reference_candidate']
        ref['url'] = None
        ref['search_query'] = 'Is this a pigeon'
        self.fails_with('opened candidate needs')

    def test_cli_rejects_invalid_json(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'broken.json'
            source.write_text('{', encoding='utf-8')
            result = subprocess.run([sys.executable, str(ROOT.parent/'validate_plan.py'), str(source)],
                                    capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn('input_error', json.loads(result.stdout))

    def test_cli_accepts_complete_example_plan_with_visible_blockers(self):
        result = subprocess.run([sys.executable, str(ROOT.parent/'validate_plan.py'), str(ROOT/'agent_completion.json')],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report['structural_valid'])
        self.assertTrue(report['assembly_blockers'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
