import pb8
from pb8 import *
from shuf import shuf
F.clear()
SN2='static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(@1); }\nstatic inline void si(S* s) { __builtin_memset(s, 0, sizeof(*s)); }\n'
a='00acc3c0'
hd=V(P+ST(a).split('struct I {')[0]+'struct T; struct Q { u32 z[9]; S* s; };\n'+X(a,'void fn_00acc2d0(T*, Q*, void*, void*, const char*)'),[''],[''],[''],[''],[''],[''])[0]
st=['s.v = G.v;','s.ty = 8;','sn(&s.nm, path);','s.p = p;','S* o = q->s;','q->s = &s;']
L=[]
for y in shuf(st,[(0,2),(4,5)],400): L.append(hd+SN2+f'int f(T* t, Q* q, void* a, void* b, const char* path, const void* p) {{ S s = {{0}}; sn(&s.nm, 0); '+y+' fn_00acc2d0(t, q, a, b, path); q->s = o; return s.er; }')
F[a]=[x.replace('@1','s') for x in L]+[x.replace('@1','n->s') for x in L]
a='00ac9870'
hd=V(P+ST(a)+X(a,"bool fn_00c5eb48(T*)"),[''],[''],[''],[''],[''],[''])[0]
st=['s.v = G.v;','I i = {0};','s.ty = 2;','s.er = 0x80010701;','i.s = &s;']
F[a]=[hd+SN2.replace('@1','s')+'void f(T* t) { fn_00c5eb48(t); S s = {0}; sn(&s.nm, 0); '+x+' t->v5(&i); s.er; s.er; }' for x in shuf(st,[(1,4)],1800)]
F[a]+=[x.replace('t->v5(&i);','I* k = &i; t->v5(k);') for x in F[a]]+[x.replace('f(T* t) {','f(T* const t) {').replace('t->v5(&i); s.er; s.er; ','t->v5(&i); u32 e = s.er; if (s.er != 0) { } ') for x in F[a]]
if __name__=='__main__': run(1500)
