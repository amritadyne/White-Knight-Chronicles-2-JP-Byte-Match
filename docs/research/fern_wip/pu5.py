import pu4,pu1,itertools
from pu4 import *
o1['K']=['if (unlikely(c)) { %s if (o->st == 11) c = false; }'%k for k in (K1,K2,K3)]
o1['O']=[]
for z_ in ('bool z = isz(o);','bool z = isf(&o->r.ty) && o->a128 == 0;','bool z = isf(&e->ty->ty) && o->a128 == 0;'):
  for c_1 in ('bool c = (o->fl & 0x200) != 0;',):
    for p in itertools.permutations([z_,c_1,'@J','@H']): o1['O'].append(' '.join(p)+' @K ')
o1['H']=['push(&t->act, o);','ph(t, o);','if (likely(o != 0)) { o->nx = t->act; t->act = o; }','((Lh*)&t->act)->ps(o);','px(&t->act, (u32)o);','pn(&t->act, &o->nx);','pp(&t->act, o);']
o1['N']=[o1['N'][0]+'static inline void pn(Op** p, Op** o) { if (likely(o != 0)) { *o = *p; *p = (Op*)o; } }\nstatic inline void pp(Op** p, Op* o) { Op* n = o ? (Op*)&o->nx : 0; if (likely(n != 0)) { n->nx = *p; *p = o; } }\n']
if __name__=='__main__':
    c0={k:v[0] for k,v in o1.items()}
    L=[];T=[]
    for O_ in range(len(o1['O'])):
        for H_ in range(len(o1['H'])): L.append(g3(dict(c0,O=o1['O'][O_],H=o1['H'][H_]))); T.append((O_,H_))
    r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); o=sorted(range(len(L)),key=lambda i:r[i]); print([(r[i],T[i]) for i in o][:24]); 
    print([(r[i],T[i]) for i in o if r[i]<900 and any(x=='cmpwi cr7,r31,0' or x=='cmpwi cr7,r28,0' for x in O[i])][:10])
    bat.show(a,O[o[0]],2300); print(o1['O'][T[o[0]][0]])
