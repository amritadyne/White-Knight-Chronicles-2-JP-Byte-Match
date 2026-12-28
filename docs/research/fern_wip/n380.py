import os,re,itertools; S=os.environ['S']; from kp import *
s='''#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); }
void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");
void operator delete(void*) throw() __asm__("fn_00bada68");
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_X { int k; Lk_X(int n) : k(n) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(k); } };
struct Mx_X { void* m; Mx_X() __asm__("fn_00bb6b74"); ~Mx_X() __asm__("fn_00bb6af4"); };
struct Lc_X { void* p; Lc_X() __asm__("fn_00bb2374"); ~Lc_X() __asm__("fn_0102b6a4"); };
typedef @C E_X;
struct Fi_X { u16 md; char h, c; int z; E_X* buf; E_X* bend; E_X* next; E_X* rend; E_X* wend; E_X* z1[11]; E_X* a; E_X* z2[3]; E_X* b; int t[3]; };
extern Fi_X g_01435080[3];
struct Mb_X { u32 w; u16 a, b; };
struct Sb_X { virtual ~Sb_X(); Mx_X mx; E_X *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; @N gc, pc, *igc, *ipc; Lc_X* loc;
  void setp(E_X* a, E_X* b) { *ipf = a; *ipn = a; *ipc = @M; } void setg(E_X* a, E_X* b, E_X* c) { *igf = a; *ign = b; *igc = @O; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }
  void init(E_X** a, E_X** b, @N* c, E_X** d, E_X** e, @N* f) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; }
  Sb_X() : loc(new Lc_X) { init(); } };
struct Fb_X : Sb_X { u32 z[5]; E_X **sa, **sb; void* cvt; E_X mc; bool wr; Mb_X st; bool cl; Fi_X* fi; explicit Fb_X(Fi_X* f) : Sb_X() { ini(f, 0); } virtual ~Fb_X();
  void ini(Fi_X* f, int w) { static Mb_X sti; cl = w == 1; wr = false; Sb_X::init(); if (f != 0) { sa = &f->a; sb = &f->b; Sb_X::init(&f->buf, &f->next, (@N*)&f->rend, &f->buf, &f->next, (@N*)&f->wend); } fi = f; st = sti; cvt = 0; } };
struct Ib_X { virtual ~Ib_X() __asm__("fn_00bae268"); u32 sd, st, ex, fl, pr, wi, ar, cs; Lc_X* loc; Ib_X() {} };
struct Os_X;
struct Is_X : Ib_X { Sb_X* sb; Os_X* ti; E_X fc; Is_X() {} virtual ~Is_X() {} void init(Sb_X* s, bool x) __asm__("fn_01025564"); void tie(Os_X* o) { ti = o; } void setf(int f) { fl |= f; } };
struct Os_X : virtual Is_X { Os_X(Sb_X* s, bool x) { init(s, x); } virtual ~Os_X(); };
struct In_X : virtual Is_X { int ch; In_X(Sb_X* s, bool x) : ch(0) { init(s, x); } virtual ~In_X(); };
extern int g_0141e3b8;
@G
struct W_X { W_X(); };
W_X::W_X() { bool d; { Lk_X k(2); if (0 <= g_0141e3b8) { ++g_0141e3b8; d = false; } else { g_0141e3b8 = 1; d = true; } } if (d) { new (&FI) Fb_X(&g_01435080[0]); new (&FO) Fb_X(&g_01435080[1]); new (&CI) In_X(&FI, true); new (&CO) Os_X(&FO, true); CI.tie(&CO); new (&FE) Fb_X(&g_01435080[2]); new (&CE) Os_X(&FE, true); CE.tie(&CO); CE.setf(2); new (&CL) Os_X(&FE, true); CL.tie(&CO); } }
'''.replace('@C','char').replace('@N','int').replace('@M','(int)(b - a)').replace('@O','(int)(c - b)')
G=['static char g_all[568] __attribute__((aligned(8)));\n#define CO (*(Os_X*)&g_all[0])\n#define CE (*(Os_X*)&g_all[56])\n#define CL (*(Os_X*)&g_all[112])\n#define FI (*(Fb_X*)&g_all[168])\n#define FO (*(Fb_X*)&g_all[280])\n#define CI (*(In_X*)&g_all[392])\n#define FE (*(Fb_X*)&g_all[456])']
s=s.replace('_X','_00bafa54')
J=[(s.replace('@G',g.replace('_X','_00bafa54')),(i,)) for i,g in enumerate(G)]
if __name__=='__main__':
  R=run('00bafa54','_ZN10W_00bafa54C1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1][:900] if x[0]>9000 else '') for x in R]); open(S+'/w23.cpp','w').write(J[R[0][2]][0])
