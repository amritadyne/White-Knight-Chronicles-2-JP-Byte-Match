import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad')
from t1 import *
S={'plain':'struct V { vf4 v; ','fl':'struct V { union { vf4 v; float f[4]; }; ','un':'union V { vf4 v; float f[4]; ','arr':'struct V { vf4 v; inline V() {} ','two':'struct V0 { vf4 v; }; struct V : V0 { ','al':'struct V { float f[4] __attribute__((aligned(16))); '}
D={}
for k,s in S.items():
  for st in ('m','st','p'):
    g={'m':'v','st':'v','p':'*(vf4*)this'}[st]
    if k=='al': g='*(vf4*)f'
    w=(lambda e: f'vec_st({e}, 0, (float*)this);') if st=='st' else (lambda e: f'{g} = {e};')
    D[k+st]='#include "wkc2_vmath.h"\nstruct A { int p; int q; };\n'+s+f'''
 inline void s0(float f) {{ vf4 t = {g}; t = vec_sld(t, VF4(0.0f), 4); {w('vec_sld(t, t, 12)')} }}
 inline void s1(float f) {{ vf4 t = {g}; t = vec_sld(t, t, 4); t = vec_sld(t, VF4(0.0f), 4); {w('vec_sld(t, t, 8)')} }}
}};
extern "C" void fn_0040ffe8(A* a, V q) {{
  if (a->q) return;
  q.s0(0.0f); q.s1(0.0f);
}}
'''
print(run(0x40ffe8,D))
