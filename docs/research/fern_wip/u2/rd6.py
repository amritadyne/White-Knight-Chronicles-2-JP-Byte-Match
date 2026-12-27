import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/gm/o3_00b3f180.cpp').read()
i=s.index('void* f('); al='static inline '+s[i:s.rindex('// as')].replace('void* f(','void* al(',1)
h=s[:i].split('\n',1)[1]
TW='__asm__ volatile ("tw 31,1,1"); '
US='static inline int us(int t) { register int r3 __asm__("3") = t; register int r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }\n'
US2='static inline void us(int t) { register u32 r3 __asm__("3") = t; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }\n'
print(os.popen("grep -rln '\"sc' /home/user/land/src/game | head -3").read()); 
h='#include "wkc2.h"\n'+h
CK=['if (n * 2 >= r->e - r->b) '+TW,'if (!(n * 2 < r->e - r->b)) '+TW]
LP=['void* p; while (!(p = al(r, n))) us(t); return p;','for (;;) { void* p = al(r, n); if (p) return p; us(t); }','void* p = al(r, n); while (!p) { us(t); p = al(r, n); } return p;']
V=[]
for u in (US,US2):
 for ck in CK:
  for lp in LP:
   for tt in ('u32','int'):
    V.append(h+al+u+'void* f(R* r, u32 n, %s t) { '%tt+ck+lp+' }\n// as ._Z1fP1Rj%s 00b3f6dc\n'%('j' if tt=='u32' else 'i'))
def g3(addr,V):
    r,D=bat.score(addr,V,fl=['-O3']); m=min(r); i=r.index(m); print(addr,sorted(r)[:8],i); 
    if m: bat.show(addr,D[i],700); open(S+'/keep/qz_%s.cpp'%addr,'w').write(V[i])
    else: open(S+'/gm/o3_%s.cpp'%addr,'w').write(V[i])
g3('00b3f6dc',V)
V=[]
for u in (US,US2):
 for ck in CK:
  for lp in LP:
   for md in ('struct Jq { R* r; u32 n; u32 c[2]; };','struct Jq { R* r; u32 n; struct { u32 a[2]; } c; };'):
    for bd in ('void* p = as(q->r, q->n, 50); fn_00bcdf90((void*)&q->c, p, q->n, 0);','R* r = q->r; u32 n = q->n; void* p = as(r, n, 50); fn_00bcdf90((void*)&q->c, p, q->n, 0);','fn_00bcdf90((void*)&q->c, as(q->r, q->n, 50), q->n, 0);'):
     V.append(h+al+u+'static inline void* as(R* r, u32 n, int t) { '+ck+lp+' }\n'+md+'\nextern "C" int fn_00bcdf90(void*, void*, u32, u32);\nvoid f(Jq* q) { '+bd+' }\n// as ._Z1fP2Jq 00b3fa38\n')
g3('00b3fa38',V)
