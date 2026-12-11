import re

src = r'C:\Users\jsotob\Desktop\Canal\videos\video-01\locucion.vtt'
dst = r'C:\Users\jsotob\Desktop\Canal\videos\video-01\locucion.srt'
text = open(src, encoding='utf-8').read().lstrip('\ufeff')
blocks = re.split(r'\n\n+', text.strip())
out = []
idx = 1
for b in blocks:
    lines = b.strip().splitlines()
    if not lines or lines[0].startswith('WEBVTT'):
        continue
    tline = None
    t_i = 0
    for i, l in enumerate(lines):
        if '-->' in l:
            tline = l
            t_i = i
            break
    if not tline:
        continue
    def norm(t):
        t = t.strip()
        if t.count(':') == 1:
            t = '00:' + t
        t = t.replace('.', ',')
        if ',' in t:
            a, ms = t.split(',', 1)
            ms = (ms + '000')[:3]
            t = a + ',' + ms
        else:
            t = t + ',000'
        return t
    start, end = [norm(x) for x in tline.split('-->')]
    content = '\n'.join(lines[t_i+1:]).strip()
    if not content:
        continue
    out.append(f"{idx}\n{start} --> {end}\n{content}")
    idx += 1
open(dst, 'w', encoding='utf-8').write('\n\n'.join(out) + '\n')
print('ok', idx - 1)
