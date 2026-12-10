"""Creature pipeline tests (stdlib unittest). Run on SAGE:
   python -m unittest discover -s Z:\\creatures-monsters\\_pipeline\\tools\\tests -v
Needs the character runner at Z:\\characters\\production\\tools\\character_pipeline (or ASOT_CHARACTER_TOOLS)."""
import copy, json, shutil, sys, tempfile, unittest
from pathlib import Path
TOOLS = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(TOOLS))
import creature_pipeline as CP
from validate_bible import validate
from creature_validators import run_checks

FIX = TOOLS.parent / '_drafts' / 'hook-horror' / 'creature.json'

def wr(p, obj):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(obj, indent=1), encoding='utf-8'); return str(p)

class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()); self.bible = json.loads(FIX.read_text(encoding='utf-8'))
        self.home = self.tmp / 'creatures' / 'hook-horror'
        wr(self.home / '00_brief' / 'creature.json', self.bible)
    def tearDown(self): shutil.rmtree(self.tmp, ignore_errors=True)
    def pipe(self, v='bare'): return CP.CreaturePipeline(self.tmp, 'hook-horror', v)
    def do_intake(self, p):
        d = self.home / '00_brief/intake/bare/v001'
        return p.record('intake', {'creature_stub': wr(d / 'creature_stub.json', self.bible), 'statblock_pins': wr(d / 'pins.json', self.bible['identity']['statblocks'])})
    def do_bible(self, p, version=1, bible=None):
        d = self.home / f'00_brief/bible/bare/v{version:03}'; b = bible or self.bible
        (d).mkdir(parents=True, exist_ok=True); (d / 'BIBLE.md').write_text('# x', encoding='utf-8')
        return p.record('bible_draft', {'creature_json': wr(d / 'creature.json', b), 'bible_md': str(d / 'BIBLE.md'), 'lore_snapshot': wr(d / 'lore.json', {'x': 1})})

class TestSchema(unittest.TestCase):
    def setUp(self): self.b = json.loads(FIX.read_text(encoding='utf-8'))
    def test_draft_valid(self): self.assertEqual(validate(self.b), [])
    def test_two_defaults_rejected(self):
        b = copy.deepcopy(self.b); b['variants'][1]['default'] = True
        self.assertTrue(any('exactly one variant must be default' in e for e in validate(b)))
    def test_height_wrong_for_quadruped(self):
        b = copy.deepcopy(self.b); b['scale']['stance'] = 'quadruped'
        self.assertTrue(any('wrong measure' in e for e in validate(b)))
    def test_climb_needs_move_clip(self):
        b = copy.deepcopy(self.b); b['behaviour']['clips'] = [c for c in b['behaviour']['clips'] if c['id'] != 'move_climb']
        self.assertTrue(any("'climb'" in e for e in validate(b)))
    def test_root_motion_required(self):
        b = copy.deepcopy(self.b); next(c for c in b['behaviour']['clips'] if c['id'] == 'attack_hook')['root_motion'] = False
        self.assertTrue(any('root_motion' in e for e in validate(b)))
    def test_unknown_field_rejected(self):
        b = copy.deepcopy(self.b); b['scale']['feet'] = 9
        self.assertTrue(any('unexpected field' in e for e in validate(b)))

class TestRunner(Base):
    def test_stage_table_swapped(self):
        self.assertIn('mesh_finish', CP.P.STAGES); self.assertNotIn('base_fit', CP.P.STAGES)
    def test_gate_order(self):
        p = self.pipe(); p.initialize()
        with self.assertRaises(CP.GateError): self.do_bible(p)          # intake not approved
        self.do_intake(p); p.validate('intake'); p.approve('intake', 'test', 'unit test')
        self.do_bible(p); p.validate('bible_draft'); p.approve('bible_draft', 'test', 'unit test')
        self.assertEqual(p.effective('bible_draft'), 'approved')
    def test_invalid_bible_blocks_validation(self):
        p = self.pipe(); p.initialize(); self.do_intake(p); p.validate('intake'); p.approve('intake', 't', 'e')
        bad = copy.deepcopy(self.bible); bad['variants'][0]['default'] = False
        self.do_bible(p, bible=bad)
        with self.assertRaises(CP.GateError): p.validate('bible_draft')
    def test_variant_shares_species_stages(self):
        p = self.pipe(); p.initialize(); self.do_intake(p); p.validate('intake'); p.approve('intake', 't', 'e')
        self.do_bible(p); p.validate('bible_draft'); p.approve('bible_draft', 't', 'e')
        f = self.pipe('feathered'); f.initialize()
        self.assertEqual(f.effective('bible_draft'), 'approved')
        with self.assertRaises(CP.GateError): f.record('intake', {})
    def test_edit_makes_stale(self):
        p = self.pipe(); p.initialize(); r = self.do_intake(p); p.validate('intake'); p.approve('intake', 't', 'e')
        Path(r['artifacts']['creature_stub']['path']).write_text('{"changed": 1}', encoding='utf-8')
        self.assertEqual(p.effective('intake'), 'stale')
    def test_review_aspects_required_for_mesh_finish(self):
        self.assertEqual(set(CP.P.ASPECTS['mesh_finish']), {'silhouette_match', 'surface_detail', 'material_read', 'scale'})
    def test_rig_needs_execution_authorization(self):
        self.assertIn('rig', CP.P.RESTRICTED_EXECUTION)

class TestQA(Base):
    def report(self, **over):
        r = {'finished': {'shells': 1, 'non_manifold_edges': 0, 'boundary_edges': 0, 'tris': 400000, 'scale_error_pct': -1.2, 'origin_z_min_cm': 0.0, 'uv_layers': 1},
             'textures': {'BC': {'px': 4096}}, 'delight': {'ratio_up_over_down': 1.1, 'bc_srgb_p02_p98': [30, 220]}}
        for k, v in over.items(): r['finished'][k] = v
        return wr(self.tmp / 'r.json', r)
    def test_good_mesh_passes(self):
        e, w, _ = run_checks('mesh_finish', {'mesh_report': self.report()}, self.bible); self.assertEqual(e, [])
    def test_over_budget_fails(self):   # Large nanite budget = 500k
        e, _, _ = run_checks('mesh_finish', {'mesh_report': self.report(tris=600000)}, self.bible); self.assertTrue(any(x.startswith('MF-4') for x in e))
    def test_open_mesh_fails(self):
        e, _, _ = run_checks('mesh_finish', {'mesh_report': self.report(shells=11883, boundary_edges=50)}, self.bible)
        self.assertTrue(any(x.startswith('MF-1') for x in e) and any(x.startswith('MF-3') for x in e))
    def test_scale_tolerance(self):
        e, _, _ = run_checks('mesh_finish', {'mesh_report': self.report(scale_error_pct=7.5)}, self.bible); self.assertTrue(any(x.startswith('MF-5') for x in e))

if __name__ == '__main__': unittest.main()
