// The wide standard streams wcin, wcout, wcerr and wclog, built like sg_00bafa54.cpp.
#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_00bb41b4 {};
extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();
inline void* operator new(__SIZE_TYPE__ n, const Nt_00bb41b4&) throw() { return fn_00bb3234(n); }
void operator delete(void*) throw() __asm__("fn_00bada68");
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_00bb41b4 { int k; Lk_00bb41b4(int n) : k(n) { fn_00b97664(k); } ~Lk_00bb41b4() { fn_00b975e8(k); } };
struct Mx_00bb41b4 { void* m; Mx_00bb41b4() __asm__("fn_00bb6b74"); ~Mx_00bb41b4() __asm__("fn_00bb6af4"); };
struct Fc_00bb41b4 { virtual ~Fc_00bb41b4(); u32 r; Fc_00bb41b4* dec() { Lk_00bb41b4 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_00bb41b4 : Fc_00bb41b4 { char m[64]; };
struct Lc_00bb41b4 { Lm_00bb41b4* p; Lc_00bb41b4() __asm__("fn_00bb2374"); ~Lc_00bb41b4() throw() { if (p != 0) delete p->dec(); } };
struct Fi_00bb41b4 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_00bb41b4 g_01435080[3];
struct Mb_00bb41b4 { u32 w; u16 a, b; };
enum Un_00bb41b4 { noinit_00bb41b4 };
template <class E> struct Sb_00bb41b4 { virtual ~Sb_00bb41b4() { delete loc; } virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_00bb41b4 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_00bb41b4* loc;
  void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; }
  Sb_00bb41b4(Un_00bb41b4) {} Sb_00bb41b4() : loc(new (*(Nt_00bb41b4*)0) Lc_00bb41b4) { init(); igf = &gf; ipf = &pf; } };
template <class E> struct Fb_00bb41b4 : Sb_00bb41b4<E> { int z0; u64 z1, z3; u64 *sa, *sb; void* cvt; E mc; bool wr; Mb_00bb41b4 st; bool cl; Fi_00bb41b4* fi;
  Fb_00bb41b4(Un_00bb41b4 u) : Sb_00bb41b4<E>(u) {} explicit Fb_00bb41b4(Fi_00bb41b4* f) : Sb_00bb41b4<E>() { ini(f, 0); } virtual ~Fb_00bb41b4() { if (cl) close(); }
  bool endw() __asm__("fn_01029e3c");
  Fb_00bb41b4* close() { Fb_00bb41b4* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_00bb41b4* f, int w) { static Mb_00bb41b4 sti; cl = w == 1; wr = false; Sb_00bb41b4<E>::init(); sa = &z1; sb = &z3;  fi = f; st = sti; cvt = 0; } };
struct Ib_00bb41b4 { virtual ~Ib_00bb41b4() __asm__("fn_00bae268"); u32 sd, st, ex, fl, pr, wi, ar, cs; Lc_00bb41b4* loc; Ib_00bb41b4() {} void clear(u32 s, bool r) __asm__("fn_00bae3b8"); void ads() __asm__("fn_00badcb0"); int rdstate() const { return st; } bool fail() const { return (rdstate() & 6) != 0; } };
template <class E> struct Os_00bb41b4;
template <class E> struct Is_00bb41b4 : Ib_00bb41b4 { Sb_00bb41b4<E>* sb; Os_00bb41b4<E>* ti; E fc; Is_00bb41b4() {} virtual ~Is_00bb41b4() {} void init(Sb_00bb41b4<E>* s, bool x) __asm__("fn_0102938c"); void tie(Os_00bb41b4<E>* o) { ti = o; } void setf(int f) { fl |= f; } void clear(int s, bool r) { Ib_00bb41b4::clear(s, r); } void setstate(int s, bool r = false) { if (s != 0) clear((int)st | s, r); } Sb_00bb41b4<E>* rdbuf() const { return sb; } };
template <class E> struct Os_00bb41b4 : virtual Is_00bb41b4<E> { Os_00bb41b4(Un_00bb41b4) { this->ads(); } Os_00bb41b4(Sb_00bb41b4<E>* s, bool x) { init(s, x); } virtual ~Os_00bb41b4() {}
  Os_00bb41b4& flush() { if (!this->Ib_00bb41b4::fail() && this->rdbuf()->pubsync() == -1) this->setstate(4); return *this; } };
template <class E> struct In_00bb41b4 : virtual Is_00bb41b4<E> { int ch; In_00bb41b4(Un_00bb41b4) { this->ads(); } In_00bb41b4(Sb_00bb41b4<E>* s, bool x) : ch(0) { init(s, x); } virtual ~In_00bb41b4() {} };
extern template struct Sb_00bb41b4<wchar_t>; extern template struct Fb_00bb41b4<wchar_t>; extern template struct Is_00bb41b4<wchar_t>; extern template struct Os_00bb41b4<wchar_t>; extern template struct In_00bb41b4<wchar_t>;
extern int g_0141e420;
extern Os_00bb41b4<wchar_t> cout_00bb41b4, cerr_00bb41b4, clog_00bb41b4;
struct W_00bb41b4 { W_00bb41b4(); ~W_00bb41b4(); };
W_00bb41b4::~W_00bb41b4() { bool l; { Lk_00bb41b4 k(2); if (--g_0141e420 == 0) l = true; else l = false; } if (l) { cout_00bb41b4.flush(); cerr_00bb41b4.flush(); clog_00bb41b4.flush(); } for (int i = 0; i < 2; ++i) ; }
struct Ii_00bb41b4 { Ii_00bb41b4() __asm__("fn_00baf4d4"); ~Ii_00bb41b4() __asm__("fn_00baf2b4"); };
static Ii_00bb41b4 ii_00bb41b4; static W_00bb41b4 wi_00bb41b4;
Fb_00bb41b4<wchar_t> fin_00bb41b4(noinit_00bb41b4), fout_00bb41b4(noinit_00bb41b4), ferr_00bb41b4(noinit_00bb41b4); In_00bb41b4<wchar_t> cin_00bb41b4(noinit_00bb41b4); Os_00bb41b4<wchar_t> cout_00bb41b4(noinit_00bb41b4), cerr_00bb41b4(noinit_00bb41b4), clog_00bb41b4(noinit_00bb41b4);
W_00bb41b4::W_00bb41b4() { bool d; { Lk_00bb41b4 k(2); if (0 <= g_0141e420) { ++g_0141e420; d = false; } else { g_0141e420 = 1; d = true; } } if (d) { new (&fin_00bb41b4) Fb_00bb41b4<wchar_t>(&g_01435080[0]); new (&fout_00bb41b4) Fb_00bb41b4<wchar_t>(&g_01435080[1]); for (int i = 0; i < 2; ++i) ; new (&ferr_00bb41b4) Fb_00bb41b4<wchar_t>(&g_01435080[2]); new (&cin_00bb41b4) In_00bb41b4<wchar_t>(&fin_00bb41b4, true); new (&cout_00bb41b4) Os_00bb41b4<wchar_t>(&fout_00bb41b4, true); cin_00bb41b4.tie(&cout_00bb41b4); new (&cerr_00bb41b4) Os_00bb41b4<wchar_t>(&ferr_00bb41b4, true); cerr_00bb41b4.tie(&cout_00bb41b4); cerr_00bb41b4.setf(2); new (&clog_00bb41b4) Os_00bb41b4<wchar_t>(&ferr_00bb41b4, true); clog_00bb41b4.tie(&cout_00bb41b4); } }
// as ._ZN10W_00bb41b4D2Ev 00bb3d74
// as ._ZN10W_00bb41b4D1Ev 00bb3f94
// as ._ZN10W_00bb41b4C1Ev 00bb41b4
// as ._ZN10W_00bb41b4C2Ev 00bb46bc
// as ._Z41__static_initialization_and_destruction_0ii 00bb4bc4
// as ._GLOBAL__D__ZN10W_00bb41b4D2Ev 00bb5594
// as ._GLOBAL__I__ZN10W_00bb41b4D2Ev 00bb55a4
