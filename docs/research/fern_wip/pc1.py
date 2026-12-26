import pb8
from pb8 import *
from shuf import shuf
F.clear()
a='00ac9870'
hd=V(P+ST(a)+X(a,"bool fn_00c5eb48(T*)"),[''],[''],[''],[''],[''],[''])[0]
st=['s.nm.s = 0;','s.nm.h = fn_00aceee0(0);','s.v = G.v;','I i = {0};','s.ty = 2;','s.er = 0x80010701;','i.s = &s;']
F[a]=[hd+'void f(T* t) { fn_00c5eb48(t); S s = {0}; '+x+' t->v5(&i); s.er; s.er; }' for x in shuf(st,[(0,1),(3,6)],1800)]
a='00acc3c0'
hd=V(P+ST(a).split('struct I {')[0]+'struct T; struct Q { u32 z[9]; S* s; };\n'+X(a,'void fn_00acc2d0(T*, Q*, void*, void*, const char*)'),[''],[''],[''],[''],[''],[''])[0]
st=['s.v = G.v;','s.ty = 8;','s.nm.s = path;','s.nm.h = fn_00aceee0(path);','s.p = p;','S* o = q->s;','q->s = &s;']
F[a]=[hd+f'int f(T* t, Q* q, {sg}) {{ S s = {{0}}; s.nm.s = 0; s.nm.h = fn_00aceee0(0); '+x+' fn_00acc2d0(t, q, a, b, path); q->s = o; return s.er; }' for x in shuf(st,[(2,3),(5,6),(0,2)],500) for sg in ('void* a, void* b, const char* path, const void* p',)]
if __name__=='__main__': run(1500)
