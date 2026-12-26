import re,itertools,os; from ng5 import *
from par import par
import sys; from stl import stf
F.clear()
z='#include "wkc2.h"\n'
for t in ('u8*','u8*'):
  for v in ('u64 r = 0; for (int i = 0; i < n; i++) r = (r << 8) | *p++; return r;','s64 r = 0; for (int i = 0; i < n; i++) r = (r << 8) | *p++; return r;','u64 r = 0; for (int i = 0; i < n; i++) { r <<= 8; r |= p[i]; } return r;','u64 r = 0; for (int i = 0; i < n; i++) { r <<= 8; r |= *p; p++; } return r;'):
    C('00ae1940','PKhi',z+'u64 f(const u8* p, int n) { %s }'%v)
for a,o in (('00ae1a54',20),('00ae1a84',25)):
  P=stf('u64','fn_00ae1940',['const u8*','int'])
  for b in ('u64 f(void* t, U u, const u8* p) { return fn_00ae1940(p + %d, 5); }'%o,'struct Q { u8 a[%d]; u8 b[5]; }; u64 f(void* t, U u, const Q* p) { return fn_00ae1940(p->b, 5); }'%o):
   for U,s_ in (('struct U { u32 x; }; ','1U'),('struct U { u8 x[4]; }; ','1U'),('typedef u32 U; ','j')):
    C(a,'Pv'+s_+('PKh' if 'Q*' not in b else 'PK1Q'),z+P+U+b)
OBJ='struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual bool v6(); int fd; };\nextern "C" { int fn_01058a48(int, s64, int, u64*); int fn_01058aa8(int, void*, u64, u64*); }\n'
for b in ('if (!o->v6()) return 0; u64 p = 0; fn_01058a48(o->fd, 0, 1, &p); return p;','u64 p = 0; if (!o->v6()) return 0; fn_01058a48(o->fd, 0, 1, &p); return p;','u64 p = 0; if (o->v6()) { fn_01058a48(o->fd, 0, 1, &p); return p; } return 0;','if (o->v6()) { u64 p = 0; fn_01058a48(o->fd, 0, 1, &p); return p; } return 0;'):
    C('00ae5ba0','P2Ob',z+OBJ+'u32 f(Ob* o) { %s }'%b)
    c=b.replace('fn_01058a48(o->fd, 0, 1, &p)','fn_01058aa8(o->fd, d, n, &p)')
    C('00ae5cf0','P2ObPvj',z+OBJ+'u32 f(Ob* o, void* d, u32 n) { %s }'%c)
    for e in ('return e;','return e - s;','return (u32)e;'):
      C('00ae5c24','P2Ob',z+OBJ+'u32 f(Ob* o) { u64 s, e; s = 0; e = 0; %s }'%re.sub(r'u64 p = 0;','',b).replace('fn_01058a48(o->fd, 0, 1, &p); return p;','fn_01058a48(o->fd, 0, 1, &s); fn_01058a48(o->fd, 0, 2, &e); fn_01058a48(o->fd, s, 0, &s); '+e))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],9)
