import shutil
R = r'Z:\creatures-monsters\_pipeline\tools\\'
def patch(fn, pairs):
    p = R + fn
    shutil.copy(p, p + '.bak_pitch')
    s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print('patched', fn)
patch('mesh_finish.py', [
    ("    p.add_argument('--yaw-deg', type=float, default=0.0)",
     "    p.add_argument('--yaw-deg', type=float, default=0.0)\n    p.add_argument('--pitch-deg', type=float, default=0.0, help='rotate about X before yaw (+90 turns an up-facing face toward -Y)')"),
    ("if A.yaw_deg: xform_both(",
     "if A.pitch_deg: xform_both(Matrix.Rotation(math.radians(A.pitch_deg), 4, 'X'))\nif A.yaw_deg: xform_both("),
])
patch('finish_wave.ps1', [
    ("[int]$Yaw = 0)", "[int]$Yaw = 0, [int]$Pitch = 0)"),
    ("--yaw-deg $Yaw ", "--yaw-deg $Yaw --pitch-deg $Pitch "),
])
patch('finish_queue.ps1', [
    ("$w, $v, $s, $y, $j = $e.Split('|')", "$w, $v, $s, $y, $j, $p = $e.Split('|'); if (-not $p) { $p = 0 }"),
    ("-Yaw $y\r\n", "-Yaw $y -Pitch $p\r\n"),
])
