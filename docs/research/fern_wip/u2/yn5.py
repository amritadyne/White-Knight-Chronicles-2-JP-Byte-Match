from alt import *
import bat,itertools
t=open(S+'/u2/yn4.py').read()
s=open(S+'/keep/hz_00af875c.cpp').read()
LV='__builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(%s, (void*)%s), %s, (void*)%s);'
m=re.search(r'const It3\* r = &R\[i\]; (.*?) \}',s); full=m[1]
L=[LV%x for x in [('0','&r->v[0]','0','&q->v[0]'),('16','&r->v[0]','0','&q->v[1]'),('0','&r->v[2]','0','&q->v[2]')]]
V=[]
for al in ('a->n = 0; a->p = 0;','a->p = 0; a->n = 0;'):
  z0=s.replace('a->n = 0; a->p = 0;',al)
  for p in itertools.permutations(range(5)):
    P=['q->a = r->a;','q->b = r->b;']+L
    V.append(z0.replace(full,' '.join(P[k] for k in p)))
  V.append(z0.replace(full,'*(u64*)&q->a = *(const u64*)&r->a; '+' '.join(L)))
B=[]
for i in range(0,len(V),80):
  r,D=bat.score('00af875c',V[i:i+80],fl=['-O2']); B+=[(x,i+j,D[j]) for j,x in enumerate(r)]
B.sort(key=lambda x:x[:2]); print([b[:2] for b in B[:8]]); bat.show('00af875c',B[0][2],900); open(S+'/keep/hz_00af875c.cpp','w').write(V[B[0][1]])
