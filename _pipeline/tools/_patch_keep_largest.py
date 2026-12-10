from pathlib import Path
import shutil
H = Path(r'Z:\creatures-monsters\_pipeline\tools')
p = H / 'mesh_finish.py'; shutil.copy2(p, H / 'mesh_finish.py.bak_keeplargest')
t = p.read_text(encoding='utf-8')
a = "p.add_argument('--device', default='GPU')"
assert a in t and '--keep-largest' not in t
t = t.replace(a, "p.add_argument('--keep-largest', action='store_true', help='drop every shell but the largest (MF-1; for fused shadow slabs or a detached part)')\n" + a, 1)
b = "    if big and shell is big[0]: continue\n"
assert t.count(b) == 1
t = t.replace(b, b + "    if A.keep_largest: reasons['floater'] += 1; drop += shell; continue\n", 1)
p.write_text(t, encoding='utf-8')
f = H / 'finish_wave.ps1'; s = f.read_text(encoding='utf-8-sig')
s = s.replace("[double]$VoxelDiv = 400)", "[double]$VoxelDiv = 400, [switch]$KeepLargest)")
s = s.replace("--voxel-div $VoxelDiv --match-ref", "--voxel-div $VoxelDiv $(if ($KeepLargest) { '--keep-largest' }) --match-ref")
assert '$KeepLargest)' in s and "'--keep-largest'" in s
f.write_text(s, encoding='utf-8')
print('patched')
