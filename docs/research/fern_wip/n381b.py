import os,re,itertools; S=os.environ['S']; from kp import *
SRC='''#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_X {};
extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();
inline void* operator new(__SIZE_TYPE__ n, const Nt_X&) throw() { return fn_00bb3234(n); }
void operator delete(void*) throw() __asm__("fn_00bada68");
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_X { int k; Lk_X(int n) : k(n) { fn_00b97664(k); } ~Lk_X() { fn_00b975e8(k); } };
struct Mx_X { void* m; Mx_X() __asm__("fn_00bb6b74"); ~Mx_X() __asm__("fn_00bb6af4"); };
struct Fc_X { virtual ~Fc_X(); u32 r; Fc_X* dec() { Lk_X k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_X : Fc_X { char m[64]; };
struct Lc_X { Lm_X* p; Lc_X() __asm__("fn_00bb2374"); ~Lc_X() throw() { if (p != 0) delete p->dec(); } };
struct Fi_X { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_X g_01435080[3];
struct Mb_X { u32 w; u16 a, b; };
enum Un_X { noinit_X };
template <class E> struct Sb_X { virtual ~Sb_X() { delete loc; } virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_X mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_X* loc; int z0; u64 z1, z3; u64 *sa, *sb;
  void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; sa = &z1; sb = &z3; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f, u64* g, u64* h) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; sa = g; sb = h; }
  Sb_X(Un_X) {} Sb_X() : loc(new (*(Nt_X*)0) Lc_X) { init(); } };
template <class E> struct Fb_X : Sb_X<E> { void* cvt; E mc; bool wr; Mb_X st; bool cl; Fi_X* fi;
  Fb_X(Un_X u) : Sb_X<E>(u) {} explicit Fb_X(Fi_X* f) : Sb_X<E>() { ini(f, 0); } virtual ~Fb_X() { if (cl) close(); }
  bool endw() __asm__("fn_010264c0");
  Fb_X* close() { Fb_X* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_X* f, int w) { static Mb_X sti; @I } };
struct Ib_X { virtual ~Ib_X() __asm__("fn_00bae268"); u32 sd, st, ex, fl, pr, wi, ar, cs; Lc_X* loc; Ib_X() {} void clear(u32 s, bool r) __asm__("fn_00bae3b8"); void ads() __asm__("fn_00badcb0"); int rdstate() const { return st; } bool fail() const { return (rdstate() & 6) != 0; } };
template <class E> struct Os_X;
template <class E> struct Is_X : Ib_X { Sb_X<E>* sb; Os_X<E>* ti; E fc; Is_X() {} virtual ~Is_X() {} void init(Sb_X<E>* s, bool x) __asm__("fn_01025564"); void tie(Os_X<E>* o) { ti = o; } void setf(int f) { fl |= f; } void clear(int s, bool r) { Ib_X::clear(s, r); } void setstate(int s, bool r = false) { if (s != 0) clear((int)st | s, r); } Sb_X<E>* rdbuf() const { return sb; } };
template <class E> struct Os_X : virtual Is_X<E> { Os_X(Un_X) { this->ads(); } Os_X(Sb_X<E>* s, bool x) { init(s, x); } virtual ~Os_X() {}
  Os_X& flush() { if (!this->Ib_X::fail() && this->rdbuf()->pubsync() == -1) this->setstate(4); return *this; } };
template <class E> struct In_X : virtual Is_X<E> { int ch; In_X(Un_X) { this->ads(); } In_X(Sb_X<E>* s, bool x) : ch(0) { init(s, x); } virtual ~In_X() {} };
extern template struct Sb_X<@C>; extern template struct Fb_X<@C>; extern template struct Is_X<@C>; extern template struct Os_X<@C>; extern template struct In_X<@C>;
extern int g_0141e3b8;
extern Os_X<@C> cout_X, cerr_X, clog_X;
struct W_X { W_X(); ~W_X(); };
@D
Fb_X<@C> fin_X(noinit_X), fout_X(noinit_X); In_X<@C> cin_X(noinit_X); Os_X<@C> cout_X(noinit_X); Fb_X<@C> ferr_X(noinit_X); Os_X<@C> cerr_X(noinit_X), clog_X(noinit_X);
W_X::W_X() { bool d; { Lk_X k(2); if (0 <= g_0141e3b8) { ++g_0141e3b8; d = false; } else { g_0141e3b8 = 1; d = true; } } if (d) { new (&fin_X) Fb_X<@C>(&g_01435080[0]); new (&fout_X) Fb_X<@C>(&g_01435080[1]); new (&cin_X) In_X<@C>(&fin_X, true); new (&cout_X) Os_X<@C>(&fout_X, true); cin_X.tie(&cout_X); new (&ferr_X) Fb_X<@C>(&g_01435080[2]); new (&cerr_X) Os_X<@C>(&ferr_X, true); cerr_X.tie(&cout_X); cerr_X.setf(2); new (&clog_X) Os_X<@C>(&ferr_X, true); clog_X.tie(&cout_X); } }
'''
D='W_X::~W_X() { bool l; { Lk_X k(2); if (--g_0141e3b8 == 0) l = true; else l = false; } if (l) { cout_X.flush(); cerr_X.flush(); clog_X.flush(); } for (int i = 0; i < 2; ++i) ; }'
PF='if (f != 0) { Sb_X<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend, &f->a, &f->b); }'
INI=['cl = w == 1; wr = false; Sb_X<E>::init(); '+PF+' fi = f; st = sti; cvt = 0;']
def mk(i,d=D,x='_00bafa54',c='char'): return SRC.replace('@I',i).replace('@D',d).replace('_X',x).replace('@C',c)
SY=[('00baf094','_ZN10W_00bafa54D2Ev'),('00baf4d4','_ZN10W_00bafa54C2Ev'),('00bafa54','_ZN10W_00bafa54C1Ev'),('00baf2b4','_ZN10W_00bafa54D1Ev'),('00baffd4','_Z41__static_initialization_and_destruction_0ii')]
if __name__=='__main__':
  J=[(mk(i),(n,)) for n,i in enumerate(INI)]
  for a,sy in SY:
    R=run(a,sy,J,['-O2']); print([(x[0],J[x[2]][1],x[1][:900] if x[0]>9000 else '') for x in R]); 
  open(S+'/w41.cpp','w').write(J[0][0])
