from alt import *
import bat
s=src('00af875c'); V=[]; i=s.index('\nvoid f('); pre=s[:i].split('struct Vx')[0]
LV='__builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(%s, (void*)%s), %s, (void*)%s);'
C1=' '.join(LV%x for x in [('0','&r->v[0]','0','&q->v[0]'),('16','&r->v[0]','0','&q->v[1]'),('0','&r->v[2]','0','&q->v[2]')])
C2='__vector signed int x0 = (__vector signed int)__builtin_altivec_lvx(0, (void*)&r->v[0]), x1 = (__vector signed int)__builtin_altivec_lvx(16, (void*)&r->v[0]); __builtin_altivec_stvx(x0, 0, (void*)&q->v[0]); __builtin_altivec_stvx(x1, 0, (void*)&q->v[1]); '+LV%('0','&r->v[2]','0','&q->v[2]')
AB='q->a = r->a; q->b = r->b; '
Q=['struct Vx { float f[4]; Vx& operator=(const Vx& o) { __builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(0, (void*)&o), 0, (void*)this); return *this; } }; ',
'struct Vx { float f[4]; }; struct V2_ { Vx a, b; V2_& operator=(const V2_& o) { __vector signed int x0 = (__vector signed int)__builtin_altivec_lvx(0, (void*)&o), x1 = (__vector signed int)__builtin_altivec_lvx(16, (void*)&o); __builtin_altivec_stvx(x0, 0, (void*)&a); __builtin_altivec_stvx(x1, 0, (void*)&b); return *this; } }; ']
for loc in ('It3* D = (It3*)a->p; const It3* R = (const It3*)s->m_8; ','const It3* R = (const It3*)s->m_8; It3* D = (It3*)a->p; '):
 for nn in ('for (u32 i = 0; i != k; i++) { %s }','for (int i = 0; i != k; i++) { %s }','for (u32 i = 0; i < k; i++) { %s }'):
  kt='u32' if 'u32' in nn else 'int'
  for b in (AB+C1,AB+C2,C1+AB,C2+AB):
   V.append(pre+Q[0]+'struct It3 { int a, b; int pad[2]; Vx v[3]; };\nvoid f(Ds* d, const Src* s) { int n = s->m_4; if (n == 0) return; Arr* a = &d->m_280; al(a, n); %s k = s->m_4; %s %s }\n// as ._Z1fP2DsPK3Src 00af875c\n'%(kt,loc,nn%('It3* q = &D[i]; const It3* r = &R[i]; '+b)))
r,D=bat.score('00af875c',V,fl=['-O2']); o=sorted(zip(r,range(len(r)))); print(o[:12]); bat.show('00af875c',D[o[0][1]],1100); open(S+'/keep/hz_00af875c.cpp','w').write(V[o[0][1]])
