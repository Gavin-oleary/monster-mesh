p = r'Z:\creatures-monsters\_pipeline\tools\finish_queue.ps1'
s = open(p, encoding='utf-8', newline='').read()
a = "$w, $v, $s, $y, $j = $e.Split('|')"
assert s.count(a) == 1
s = s.replace(a, "$w, $v, $s, $y, $j, $p = $e.Split('|'); if (-not $p) { $p = 0 }")
b = '-Yaw $y'
assert s.count(b) == 1, s.count(b)
s = s.replace(b, '-Yaw $y -Pitch $p')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
