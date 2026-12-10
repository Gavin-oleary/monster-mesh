import shutil
p = 'Z:/creatures-monsters/_pipeline/tools/author_motion.py'
s = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
old = 'def limb_attack(role_list, lunge=0.05):' + nl + '    def f(t):'
assert s.count(old) == 1, s.count(old)
shutil.copy(p, p + '.bak_limbless')
new = 'def limb_attack(role_list, lunge=0.05):' + nl + '    if not role_list: return bite   # legless bodies (worms): fall back to a bite strike (Claude 2026-12-09)' + nl + '    def f(t):'
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('patched')
