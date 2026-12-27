import pu3,pu1
from pu3 import *
i=pu1.B.index('@I'); j=pu1.B.index('if ((@X)')
pu1.B=pu1.B[:i]+'@I @O'+pu1.B[j:].replace('unlikely(z)','unlikely(@z)')
z='bool z = isf(&e->ty->ty) && e->o->a128 == 0;'; zf='bool z = ez(e);'
P='@H'; J='@J'; C='bool c = (o->fl & 0x200) != 0;'; C2='bool c = (e->o->fl & 0x200) != 0;'
Kq=[k.replace('o->','e->o->') for k in o1['K'][:3]]+['if (unlikely(c)) { tr(e->o); if (e->o->st == 11) c = false; }','Op* q = e->o; if (unlikely(c)) { tr(q); if (q->st == 11) c = false; }','if (unlikely(c)) { c = !tc(e->o); }','if (unlikely(c)) { if (tc(e->o)) c = false; }','if (unlikely(c) && tc(e->o)) c = false;']
o1['K']=Kq
o1['O']=[' '.join(x)+' @K ' for z_ in (z,zf) for x in ((z_,J,P,C),(z_,P,J,C),(J,z_,P,C),(z_,J,P,C2),(J,P,C,z_),(P,J,C,z_),(J,P,z_,C),(z_,J,C2,P))]
o1['z']=['z','!!z','z == true','(int)z','z != false']
o1['N']=[o1['N'][0]+'static inline bool ez(const Ev* e) { return isf(&e->ty->ty) && e->o->a128 == 0; }\nstatic inline bool tc(Op* o) { tr(o); return o->st == 11; }\n']
def g3(c):
    s=pu1.h+pu1.B
    for k in 'OVUIJKXNHz': s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__': desc(a,o1,g3,100)
