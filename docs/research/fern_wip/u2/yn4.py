from alt import *
import bat
exec(open(S+'/u2/yn3.py').read().split('V=[]; ')[1].split('for loc in')[0].replace("i=s.index","s=src('00af875c'); i=s.index")) if 0 else None
t=open(S+'/u2/yn3.py').read(); exec(t[t.index("LV="):t.index("for loc in")])
s=src('00af875c'); i=s.index('\nvoid f('); pre=s[:i].split('struct Vx')[0]; V=[]
T3='struct It3 { int a, b; int pad[2]; Vx v[3]; };\n'
RL='for (u32 i = 0; i != k; i++) { It3* q = &D[i]; const It3* r = &R[i]; %s }'
for loc in ('It3* D = (It3*)a->p; const It3* R = (const It3*)s->m_8; ','const It3* R = (const It3*)s->m_8; It3* D = (It3*)a->p; '):
 for b in (AB+C1,AB+C2):
  for hd in ('int n = s->m_4; if (n == 0) return; Arr* a = &d->m_280; al(a, n); u32 k = s->m_4; if (k == 0) return; ','if (s->m_4 == 0) return; Arr* a = &d->m_280; al(a, s->m_4); u32 k = s->m_4; if (k == 0) return; ','u32 k = s->m_4; if (k == 0) return; Arr* a = &d->m_280; al(a, k); k = s->m_4; if (k == 0) return; ','int k = s->m_4; if (k == 0) return; Arr* a = &d->m_280; al(a, k); k = s->m_4; if (k == 0) return; ','if (s->m_4 != 0) { Arr* a = &d->m_280; al(a, s->m_4); u32 k = s->m_4; if (k != 0) { '):
   for lp in (RL,RL.replace('u32 i = 0; i != k','int i = 0; i != (int)k'),'u32 i = 0; do { It3* q = &D[i]; const It3* r = &R[i]; %s } while (++i != k);'):
    body=hd+loc+lp%b+(' } }' if hd.endswith('{ ') else '')
    V.append(pre+Q[0]+T3+'void f(Ds* d, const Src* s) { %s }\n// as ._Z1fP2DsPK3Src 00af875c\n'%body)
r,D=bat.score('00af875c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00af875c',D[o[0][1]],1100); open(S+'/keep/hz_00af875c.cpp','w').write(V[o[0][1]])
