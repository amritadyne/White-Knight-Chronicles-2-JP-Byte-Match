# stage.py: Squirrel sources -> $S/stage/{src/game/squirrel,include/squirrel} and symbol lines
import re,shutil,pickle,sys; from pathlib import Path; sys.path.insert(0,'tools')
S=Path('/tmp/claude-0/s/551377546439/scratchpad'); O=S/'stage'; shutil.rmtree(O,ignore_errors=True)
(O/'src/game/squirrel').mkdir(parents=True); (O/'include/squirrel').mkdir(parents=True)
names=['sqapi','sqbaselib','sqclass','sqcompiler','sqdebug','sqfuncstate','sqlexer','sqmem','sqobject','sqstate','sqstdaux','sqtable','sqvm']
README='''# Squirrel 2.2.3 (altered)

The game's script engine. The original program contains release 2.2.3; these
files are Alberto Demichelis's release 2.2.4 (as bundled with SuperTux 0.3.3)
changed back to what the program shows, under Squirrel's own licence
([COPYRIGHT](COPYRIGHT)), not this repository's. The sources are in
`src/game/squirrel/`, the addresses in `config/symbols.txt`.

Changes to the released files:

- `sqvm.cpp`: `StartCall` fills default parameters the 2.2.3 way (no check
  that enough of them exist); `_OP_LINE` calls the debug hook with `'r'`.
  Fifteen unused declarations stand in for the ones the SDK's headers had:
  GCC hands out stack slots by numbers that count declarations.
- `sqlexer.cpp`: the game copies Shift-JIS character pairs in strings whole
  (lead bytes 0x81-0x9f and 0xe0 up).
- `sqmem.cpp`: the game counts its blocks and bytes.
- The C library's headers are replaced by `libc/`, which declares what the
  sources use the way the original compiler saw it (Dinkumware's inline
  `<ctype.h>`, `_Setjmp`, a `throw()` placement new and its
  `operator delete`).
- Files the program doesn't use (the standard library but `sqstdaux`) are left
  out.
'''
Q=S/'sq2'; need=set(); todo=[Q/'src'/(n+'.cpp') for n in names]
note='// Squirrel 2.2.3, ALTERED for this decompilation: reconstructed from release 2.2.4\n// (licence: include/squirrel/COPYRIGHT). Changes are described in include/squirrel/README.md.\n'
def conv(t,pre):
    t=t.replace('\r\n','\n'); t=re.sub(r'^[ \t]*#[ \t]*include[ \t]*<squirrel\.h>',f'#include "squirrel.h"',t,flags=re.M)
    t=re.sub(r'^([ \t]*#[ \t]*include[ \t]*)<(sq\w+\.h)>',r'\1"\2"',t,flags=re.M)
    t=re.sub(r'^[ \t]*#[ \t]*include[ \t]*<(?!crtdbg)[\w.]+>',lambda m:f'#include "{pre}libc/'+re.search(r'<([^>]+)>',m.group(0))[1].replace('.h','')+'.h"',t,flags=re.M)
    for h in re.findall(r'^\s*#\s*include\s*"(sq\w+\.h)"',t,re.M):
        if h not in need: need.add(h); todo.append(Q/'inc'/h)
    if pre: t=re.sub(r'^([ \t]*#[ \t]*include[ \t]*")(sq)',r'\1squirrel/\2',t,flags=re.M).replace('squirrel/squirrel/','squirrel/')
    return '\n'.join(x.rstrip() for x in t.split('\n')).rstrip('\n')+'\n'
while todo:
    p=todo.pop(0); cpp=p.suffix=='.cpp'
    pad='extern int '+', '.join(f'sq_unused_{i}' for i in range(15))+';   // see include/squirrel/README.md\n' if p.name=='sqvm.cpp' else ''
    (O/('src/game/squirrel' if cpp else 'include/squirrel')/p.name).write_text(note+pad+conv(p.read_text(encoding='latin-1'),'squirrel/' if cpp else ''),encoding='utf-8')
L=O/'include/squirrel/libc'; L.mkdir()
for h in (Q/'sys').iterdir():
    if h.name in ('time.h','new.h'): continue
    t=h.read_text(); t=re.sub(r'<([\w.]+)>',lambda m:'"'+m[1].replace('.h','')+'.h"',t)
    (L/(h.name.replace('.h','')+'.h')).write_text('// The part of <'+h.name+'> Squirrel needs, as the original compiler saw it.\n'+t)
shutil.copy(S/'dl/st3/supertux-0.3.3/external/squirrel/COPYRIGHT',O/'include/squirrel/COPYRIGHT')
(O/'include/squirrel/README.md').write_text(README)
out,ext=pickle.load(open(S/'sqm.pkl','rb')); L=[]
for f,v in sorted(out.items(),key=lambda x:x[1][0]):
    if v[3] in names: L.append(f"{v[0]:08x} "+(f'src/game/squirrel/{v[3]}.cpp:{f}' if '_GLOBAL_' in f else f))
(O/'symbols').write_text('\n'.join(L)+'\n'); print(len(L),sorted(need))
