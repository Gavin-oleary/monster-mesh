"""Create a creature package from a validated draft and register intake + bible_draft (validation gates auto-approved under PD-14).
python setup_package.py <slug> [--variant base_id]   (reads _drafts/<slug>/creature.json, BIBLE.md)"""
import json, shutil, sys, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE))
import creature_pipeline as CP
slug = sys.argv[1]; draft = ROOT / '_drafts' / slug
b = json.loads((draft / 'creature.json').read_text(encoding='utf-8')); base = next(v['id'] for v in b['variants'] if v['kind'] == 'base')
home = ROOT / 'creatures' / slug
if home.exists(): sys.exit('package exists: ' + str(home))
for d in ['00_brief/state', '00_brief/variants', '01_references/source', '01_references/candidates', '01_references/approved', '01_references/turnarounds',
          '02_generation', '04_mesh', '05_materials', '07_rig', '08_review', '09_exports', '90_legacy']:
    (home / d).mkdir(parents=True, exist_ok=True)
shutil.copy2(draft / 'creature.json', home / '00_brief' / 'creature.json')
p = CP.CreaturePipeline(ROOT, slug, base); p.initialize()
i = home / '00_brief/intake' / base / 'v001'; i.mkdir(parents=True)
shutil.copy2(draft / 'creature.json', i / 'creature_stub.json')
(i / 'statblock_pins.json').write_text(json.dumps(b['identity']['statblocks'], indent=1), encoding='utf-8')
p.record('intake', {'creature_stub': str(i / 'creature_stub.json'), 'statblock_pins': str(i / 'statblock_pins.json')}, notes='Auto intake from master index + pinned statblocks')
AUTO = ('pipeline-auto', 'validation gate passed; auto-approval of validation-only gates is PD-14 (provisional)')
p.validate('intake'); p.approve('intake', *AUTO)
bd = home / '00_brief/bible' / base / 'v001'; bd.mkdir(parents=True)
for f in ('creature.json', 'BIBLE.md'): shutil.copy2(draft / f, bd / f)
shutil.copy2(ROOT / '_inputs' / 'lore' / f'{slug}.lore.json', bd / 'lore_snapshot.json')
p.record('bible_draft', {'creature_json': str(bd / 'creature.json'), 'bible_md': str(bd / 'BIBLE.md'), 'lore_snapshot': str(bd / 'lore_snapshot.json')}, notes='Auto-drafted by draft_bible.py')
p.validate('bible_draft'); p.approve('bible_draft', *AUTO)
print(p.progress())
