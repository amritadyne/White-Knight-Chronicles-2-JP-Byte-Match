from rr3 import *
s=open(S+'/u2/rs6.py').read(); M=re.search(r"M='([^']*)'",s)[1].split()
D='#include "wkc2.h"\ntypedef void (*Fp)();\nextern "C" { '+' '.join('void fn_00a%s();'%m for m in M)+' }\n'
import random
R=random.Random(3)
base=[i for i in range(33) if i not in(24,25)]
V=[]
Os=[]
for tail in ([24,25],[25,24]):
  o=base+tail
  for p in range(0,34): Os.append(o[:p]+['P']+o[p:])
for p in range(17,34):
  o=list(range(33)); Os.append(o[:p]+['P']+o[p:])
for sg in (0,1,2):
  for o in Os:
    if sg==0: st='struct Tb { Fp p[36]; }; extern Tb g_015348e4_; extern Tb* g_01531654_;'; pre='Tb* t = &g_015348e4_; '; f=lambda i:'t->p[%d]'%i; P='g_01531654_ = t;'
    if sg==1: st='struct Tb { %s }; extern Tb g_015348e4_; extern Tb* g_01531654_;'%' '.join('Fp f%d;'%i for i in range(33)); pre=''; f=lambda i:'g_015348e4_.f%d'%i; P='g_01531654_ = &g_015348e4_;'
    if sg==2: st='struct Tb { %s }; extern Tb g_015348e4_; extern Tb* g_01531654_;'%' '.join('void (*f%d)(%s);'%(i,'') for i in range(33)); pre='Tb& t = g_015348e4_; '; f=lambda i:'t.f%d'%i; P='g_01531654_ = &t;'
    V.append(D+st+'\nvoid f() { '+pre+' '.join(P if i=='P' else '%s = fn_00a%s;'%(f(i),M[i]) for i in o)+' }\n// as ._Z1fv 00a49094\n')
r,DD=bat.score('00a49094',V,fl=['-O2']); m=sorted(range(len(V)),key=lambda i:r[i]); print([(r[i],i//len(Os),[x for x in Os[i%len(Os)]].index('P')) for i in m[:8]]); bat.show('00a49094',DD[m[0]],900)
open(S+'/u2/last_00a49094.cpp','w').write(V[m[0]])
if r[m[0]]==0: open(S+'/gm/u2_00a49094.cpp','w').write(V[m[0]])
