"""Rebuild references/INDEX.md from references/handbook/*.md. Run from the skill root."""
import os, re
src = 'references/handbook'
out = ["# Dentistry Handbook 2027: section index\n",
       "One file per handbook page in `references/handbook/`. Headings listed with line numbers so a file can be read from the right offset. `##` = section, `###` = subsection.\n"]
for f in sorted(os.listdir(src)):
    lines = open(os.path.join(src, f), encoding='utf8').read().split('\n')
    title = next(l[2:] for l in lines if l.startswith('# '))
    out.append(f"## {f}: {title} ({len(lines)} lines)\n")
    for i, l in enumerate(lines, 1):
        m = re.match(r'(#{2,3}) (.*)', l)
        if m and not m.group(2).startswith('Viva'):
            out.append(f"{'  ' if len(m.group(1)) == 3 else ''}- L{i} {m.group(2)}")
    out.append('')
open('references/INDEX.md', 'w', encoding='utf8').write('\n'.join(out) + '\n')
