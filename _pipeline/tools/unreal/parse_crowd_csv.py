"""Pairs the csvprofile captures from a ue_lineup run (empty, 24 copies per Nanite creature, in run order)
and writes GPU / frame times into lineup_report.json['crowd'][slug]. Usage: parse_crowd_csv.py <lineup_dir> [csv_dir]"""
import csv, glob, json, os, statistics, sys
out = sys.argv[1]; cdir = sys.argv[2] if len(sys.argv) > 2 else r'X:\UE_Projects\ASOT_YP_Rebuild\Saved\Profiling\CSV'
rep = json.load(open(os.path.join(out, 'lineup_report.json')))
slugs = list(rep['crowd'].keys())
log = open(os.path.join(out, 'lineup.log'), encoding='utf-8', errors='ignore').read()
files = [l.split('Writing CSV to file : ')[1].strip() for l in log.splitlines() if 'Writing CSV to file : ' in l]
assert len(files) == 2 * len(slugs), (len(files), slugs)
def stats(p):
    rows = list(csv.reader(open(p, encoding='utf-8', errors='ignore')))
    head = rows[0]; data = [r for r in rows[1:] if len(r) == len(head) and r[0] not in ('[HasHeaderRowAtEnd]',)]
    def col(name):
        if name not in head: return None
        i = head.index(name); v = []
        for r in data:
            try: v.append(float(r[i]))
            except ValueError: pass
        return round(statistics.median(v), 3) if v else None
    gpu = next((c for c in ('GPU/Total', 'GPUTime', 'GPU') if c in head), None)
    return {'gpu_col': gpu, 'gpu_ms': col(gpu) if gpu else None, 'frame_ms': col('FrameTime'), 'render_thread_ms': col('RenderThreadTime'),
            'game_thread_ms': col('GameThreadTime'), 'gpu_cols_seen': [c for c in head if c.startswith('GPU') and 'Mem' not in c][:8]}
for k, s in enumerate(slugs):
    e, c = stats(files[2 * k]), stats(files[2 * k + 1])
    d = rep['crowd'][s]
    d['csv'] = {'empty': files[2 * k], '24_copies': files[2 * k + 1]}
    d['gpu_ms_empty'], d['gpu_ms_24_copies'] = e['gpu_ms'], c['gpu_ms']
    d['gpu_delta_ms'] = round(c['gpu_ms'] - e['gpu_ms'], 3) if e['gpu_ms'] is not None and c['gpu_ms'] is not None else None
    d['render_thread_delta_ms'] = round(c['render_thread_ms'] - e['render_thread_ms'], 3) if e['render_thread_ms'] is not None and c['render_thread_ms'] is not None else None
    d['gpu_col'] = e['gpu_col']; d['gpu_cols_seen'] = e['gpu_cols_seen']
    d['method'] = 'csvprofile 80 frames, median; editor -RenderOffScreen on SAGE; 0 vs 24 copies in view'
json.dump(rep, open(os.path.join(out, 'lineup_report.json'), 'w'), indent=1)
print(json.dumps(rep['crowd'], indent=1))
