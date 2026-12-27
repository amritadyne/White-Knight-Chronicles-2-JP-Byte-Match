import pu5,pu1
from pu5 import *
o1['H']=['pp(&t->act, o);','pp2(t, o);']
o1['N']=[o1['N'][0]+'static inline void pp2(T* t, Op* o) { Op* n = o ? (Op*)&o->nx : 0; if (likely(n != 0)) { n->nx = t->act; t->act = o; } }\nstatic inline bool gc(const Op* o) { return (o->fl & 0x200) != 0; }\n']
o1['O']=[]
for tz in ('bool','u8','int'):
  for tc in ('bool','u8','int'):
    for zv in ('isz(o)','isf(&o->r.ty) && o->a128 == 0'):
      for cv in ('(o->fl & 0x200) != 0','gc(o)','(o->fl >> 9) & 1'):
        z_='%s z = %s;'%(tz,zv); c_1='%s c = %s;'%(tc,cv)
        for p in ([z_,'@J','@H',c_1],[c_1,z_,'@J','@H'],[z_,c_1,'@J','@H'],[c_1,z_,'@H','@J']): o1['O'].append(' '.join(p)+' @K ')
o1['K']+=[k.replace('c = false','c = 0') for k in ()]+['bool g = c; if (unlikely(c)) { %s if (o->st == 11) g = false; } c = g;'%k for k in (K1,K2)]
if __name__=='__main__': desc(a,o1,g3,95)
