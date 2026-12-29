# shared header for the "load buffer" callbacks (h1992+)
exec(open('/tmp/claude-0/rh3.py').read())
import sys; sys.path.insert(0,'build/heron'); from nsc import *
exec(open('/tmp/claude-0/h1988.py').read().split("go2('0052f0fc'")[0].split("import thr\n")[1])
import thr,re
from concurrent.futures import ThreadPoolExecutor
HX='''
struct Hx; struct X;
extern "C" { void fn_001660f4(Hx*, int, u32) throw(); void fn_00166090(Hx*, int, u32) throw(); void fn_00bc37e0(Hx*, u32, int, int); void fn_00bc3800(X*, Hx*, int, int); u32 fn_00bc3850(char*); R20 fn_000ee2cc(R20, X*, const void*, u32); R20 fn_000ee1ec(X*, const void*, u32); R12 fn_000ee5a8(X*, const void*, u32); u32 fn_00bc37b0(const char*); u32 fn_00bc5b00(char*, u32); }
struct Hy { void* h; ~Hy() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Hx : Hy { Hx(u32 n, int a, int b) { fn_00bc37e0(this, n, a, b); } bool ok() const { return h != 0; } };
struct X { char q[16]; void* h; char r[4]; bool ok() const { return h != 0; } X(const Hx& o) { fn_00bc3800(this, (Hx*)&o, 0, 0); } ~X() { ((Hy*)&h)->~Hy(); } };
static inline char* d0(const RIt& i) { return (char*)(*(u32*)i.a.p + i.k); }
template<int N> static inline char* dt(const Rf<N>& r) { return d0(r.p->e[0]); }
'''
