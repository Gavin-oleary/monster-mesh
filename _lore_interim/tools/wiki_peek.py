import json, re, sys
for pg in sys.argv[1:]:
    d = json.load(open(rf'Z:\creatures-monsters\_lore_interim\wiki_raw\{pg}.json', encoding='utf-8'))
    t = d.get('parse', {}).get('wikitext', '')
    t = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'\{\{[^{}]*\}\}', '', t); t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t); t = re.sub(r"'{2,}", '', t)
    t = re.sub(r'\n{2,}', '\n', t)
    i = t.find('==Appearance=='); i = i if i >= 0 else t.find('==Description==')
    print('#####', pg, len(t)); print(t[max(i, 0):max(i, 0) + 1500]); print()
