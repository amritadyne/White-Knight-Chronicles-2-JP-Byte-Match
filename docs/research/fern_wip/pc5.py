import pc2
from pc2 import *
F.clear()
GO=['static inline int go(T* t, S* s) { I i = {0}; i.s = s; t->v5(&i); return s->er; }','static inline int go(T* t, S* s) { I i = {0}; i.s = s; s->er = 0x80010701; t->v5(&i); return s->er; }','static inline int go(T* t, S* s) { s->er = 0x80010701; I i = {0}; i.s = s; t->v5(&i); return s->er; }','static inline int go(T* t, S* s) { I i = {0}; s->er = 0x80010701; i.s = s; t->v5(&i); return s->er; }']
GO+=[g.replace('t->v5(&i); return s->er;','t->v5(&i); int e = s->er; return e;').replace('s->er; }','s->er; }') for g in GO[:1]]
for a,ex,pre,post in (('00ac9870',['s.ty = 2;'],'void f(T* t) {','}'),('00ac96f4',['s.ty = 0;','s.p = &t->q104;','s.w = 48;'],'void f(T* t) {',' t->v6(); }'),('00ac87a8',['s.ty = 1;','s.p = path;','s.w = t->w140 << 3;'],'void f(T* t, void* path) {','}')):
  hd=V(P+ST(a)+X(a,"bool fn_00c5eb48(T*)"),[''],[''],[''],[''],[''],[''])[0]
  F[a]=[]
  for g in GO:
    st=['s.v = G.v;']+(['s.er = 0x80010701;'] if '0x8001' not in g else [])+ex
    for y in shuf(st,[],200):
      for z in ('go(t, &s); s.er;',):
        F[a].append(hd+SN2.replace('@1','s')+g+'\n'+pre+' fn_00c5eb48(t); S s = {0}; sn(&s.nm, 0); '+y+z+post)
if __name__=='__main__': run(1500)
