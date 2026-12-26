import pc2
from pc2 import *
F.clear()
for a,ex,pre,post in (('00ac96f4',['s.ty = 0;','s.p = &t->q104;','s.w = 48;'],'void f(T* t) {',' t->v6(); }'),('00ac87a8',['s.ty = 1;','s.p = path;','s.w = t->w140 << 3;'],'void f(T* t, void* path) {','}')):
  hd=V(P+ST(a)+X(a,"bool fn_00c5eb48(T*)"),[''],[''],[''],[''],[''],[''])[0]
  st=['s.v = G.v;','I i = {0};','s.er = 0x80010701;','i.s = &s;']+ex
  F[a]=[hd+SN2.replace('@1','s')+pre+' fn_00c5eb48(t); S s = {0}; sn(&s.nm, 0); '+x+' t->v5(&i); s.er; s.er; '+post for x in shuf(st,[(1,3)],2500)]
if __name__=='__main__': run(1500)
