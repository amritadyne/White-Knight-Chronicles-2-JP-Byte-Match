import qc1,bat
from qc1 import *
c0={k:v[0] for k,v in o1.items()}
L=[];T=[]
o1['Pa']+=['((Ba_*)a)']; 
import itertools
xs=dict(Pa=[0,1],Pb=[0,1],La=[0,1],Va=[0,1,2],Vb=[0,1,2])
H2=qc1.h
def g2(c,k): 
    x=g(c)
    if k==1: x=x.replace('static inline bool vq(const V& av, const V& bv) {','static inline bool vq(const V& av, const V& bv) { return av != nv && av == bv; } static inline bool vq_(const V& av, const V& bv) {')
    if k==2: x=x.replace('static inline bool vq(const V& av, const V& bv) {','static inline bool vq(const V& av, const V& bv) { return !av.eq(nv) && av.eq(bv); } static inline bool vq_(const V& av, const V& bv) {')
    if k==3: x=x.replace('static inline bool isP(const P* p) {','static inline bool isP(const P* p) { int t = p->ty; return t == 10 || t == 6; } static inline bool isP_(const P* p) {')
    if k==4: x=x.replace('extern const V nv','extern V nv')
    return x
for co in itertools.product(*xs.values()):
  for k in range(5):
    c=dict(c0,**{q:o1[q][i] for q,i in zip(xs,co)}); L.append(g2(c,k)); T.append((co,k))
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); o=sorted(range(len(L)),key=lambda i:r[i]); print('RR',[(r[i],T[i]) for i in o][:16])
good=[i for i in o if r[i]<999 and any('addi r0,r11,80' in x for x in O[i]) ]; print([(r[i],T[i]) for i in good][:8])
bat.show(a,O[good[0] if good else o[0]],1600)
