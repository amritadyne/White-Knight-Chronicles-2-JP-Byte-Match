// The standard streams cin, cout, cerr and clog: Init's constructor and destructor and the file's static init. The constructors still differ in registers and the order of the clean-up blocks.
#include "wkc2.h"
typedef __SIZE_TYPE__ sz;
extern "C" { void fn_00b97664(int); void fn_00b975e8(int); int fn_00b9020c(void*); }
struct Nt_00bafa54 {};
extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();
inline void* operator new(__SIZE_TYPE__ n, const Nt_00bafa54&) throw() { return fn_00bb3234(n); }
void operator delete(void*) throw() __asm__("fn_00bada68");
inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }
void operator delete(void*, void*) throw() __asm__("fn_00bada9c");
struct Lk_00bafa54 { int k; Lk_00bafa54(int n) : k(n) { fn_00b97664(k); } ~Lk_00bafa54() { fn_00b975e8(k); } };
struct Mx_00bafa54 { void* m; Mx_00bafa54() __asm__("fn_00bb6b74"); ~Mx_00bafa54() __asm__("fn_00bb6af4"); };
struct Fc_00bafa54 { virtual ~Fc_00bafa54(); u32 r; Fc_00bafa54* dec() { Lk_00bafa54 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_00bafa54 : Fc_00bafa54 { char m[64]; };
struct Lc_00bafa54 { Lm_00bafa54* p; Lc_00bafa54() __asm__("fn_00bb2374"); ~Lc_00bafa54() throw() { if (p != 0) delete p->dec(); } };
struct Fi_00bafa54 { u16 md; char h, c; int z; char* buf; char* bend; char* next; char* rend; char* wend; int z1[11]; u64 a, z2, b; int t[4]; };
extern Fi_00bafa54 g_01435080[3];
struct Mb_00bafa54 { u32 w; u16 a, b; };
struct Id_00bafa54 { u32 n; Id_00bafa54(u32 v = 0) : n(v) {} };
template <class E> struct Cv_00bafa54 { static Id_00bafa54 id; };
template <class E> Id_00bafa54 Cv_00bafa54<E>::id;
// the vtable of a template: its functions are instantiated after the objects, which gives the second static init
template <class E> struct stub_00baf054 { u32* p; stub_00baf054(u32* q) : p(q) {} virtual void f() { *p = Cv_00bafa54<E>::id.n; } };
extern "C" void stub_00baf054_a(stub_00baf054<char>* p, u32* q) { new (p) stub_00baf054<char>(q); }
enum Un_00bafa54 { noinit_00bafa54 };
template <class E> struct Sb_00bafa54 { virtual ~Sb_00bafa54() { delete loc; } virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void va(); virtual void vb(); virtual void vc(); virtual void vd(); virtual int sync(); int pubsync() { return sync(); }
  Mx_00bafa54 mx; E *gf, *pf, **igf, **ipf, *gn, *pn, **ign, **ipn; E *gc, *pc, **igc, **ipc; Lc_00bafa54* loc;
  void setp(E* a, E* b) { *ipf = a; *ipn = a; *ipc = b; } void setg(E* a, E* b, E* c) { *igf = a; *ign = b; *igc = c; }
  void init() { igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; setp(0, 0); setg(0, 0, 0); }
  void init(E** a, E** b, E** c, E** d, E** e, E** f) { igf = a; ipf = d; ign = b; ipn = e; igc = c; ipc = f; }
  Sb_00bafa54(Un_00bafa54) {} Sb_00bafa54() : loc(new (*(Nt_00bafa54*)0) Lc_00bafa54) { init(); ipf = &pf; ipn = &pn; ipc = &pc; } };
template <class E> struct Fb_00bafa54 : Sb_00bafa54<E> { int z0; u64 z1, z3; u64 *sa, *sb; void* cvt; E mc; bool wr; Mb_00bafa54 st; bool cl; Fi_00bafa54* fi;
  Fb_00bafa54(Un_00bafa54 u) : Sb_00bafa54<E>(u) {} explicit Fb_00bafa54(Fi_00bafa54* f) : Sb_00bafa54<E>() { ini(f, 0); } virtual ~Fb_00bafa54() { if (cl) close(); }
  bool endw() __asm__("fn_010264c0");
  Fb_00bafa54* close() { Fb_00bafa54* r; if (fi == 0) r = 0; else { r = this; if (!endw()) r = 0; if (fn_00b9020c(fi) != 0) r = 0; } ini(0, 2); return r; }
  void ini(Fi_00bafa54* f, int w) { static Mb_00bafa54 sti; cl = w == 1; wr = false; Sb_00bafa54<E>::init(); sa = &z1; sb = &z3; if (f != 0) { Sb_00bafa54<E>::init(&f->buf, &f->next, &f->rend, &f->buf, &f->next, &f->wend); sa = &f->a; sb = &f->b; } fi = f; st = sti; cvt = 0; } };
struct Ib_00bafa54 { virtual ~Ib_00bafa54() __asm__("fn_00bae268"); u32 sd, st, ex, fl, pr, wi, ar, cs; Lc_00bafa54* loc; Ib_00bafa54() {} void clear(u32 s, bool r) __asm__("fn_00bae3b8"); void ads() __asm__("fn_00badcb0"); int rdstate() const { return st; } bool fail() const { return (rdstate() & 6) != 0; } };
template <class E> struct Os_00bafa54;
template <class E> struct Is_00bafa54 : Ib_00bafa54 { Sb_00bafa54<E>* sb; Os_00bafa54<E>* ti; E fc; Is_00bafa54() {} virtual ~Is_00bafa54() {} void init(Sb_00bafa54<E>* s, bool x) __asm__("fn_01025564"); void tie(Os_00bafa54<E>* o) { ti = o; } void setf(int f) { fl |= f; } void clear(int s, bool r) { Ib_00bafa54::clear(s, r); } void setstate(int s, bool r = false) { if (s != 0) clear((int)st | s, r); } Sb_00bafa54<E>* rdbuf() const { return sb; } };
template <class E> struct Os_00bafa54 : virtual Is_00bafa54<E> { Os_00bafa54(Un_00bafa54) { this->ads(); } Os_00bafa54(Sb_00bafa54<E>* s, bool x) { for (int i = 0; i < 2; ++i) ; init(s, x); } virtual ~Os_00bafa54() {}
  Os_00bafa54& flush() { if (!this->Ib_00bafa54::fail() && this->rdbuf()->pubsync() == -1) this->setstate(4); return *this; } };
template <class E> struct In_00bafa54 : virtual Is_00bafa54<E> { int ch; In_00bafa54(Un_00bafa54) { this->ads(); } In_00bafa54(Sb_00bafa54<E>* s, bool x) : ch(0) { init(s, x); } virtual ~In_00bafa54() {} };
extern template struct Sb_00bafa54<char>; extern template struct Fb_00bafa54<char>; extern template struct Is_00bafa54<char>; extern template struct Os_00bafa54<char>; extern template struct In_00bafa54<char>;
extern int g_0141e3b8;
extern Os_00bafa54<char> cout_00bafa54, cerr_00bafa54, clog_00bafa54;
struct W_00bafa54 { W_00bafa54(); ~W_00bafa54(); };
W_00bafa54::~W_00bafa54() { bool l; { Lk_00bafa54 k(2); if (--g_0141e3b8 == 0) l = true; else l = false; } if (l) { cout_00bafa54.flush(); cerr_00bafa54.flush(); clog_00bafa54.flush(); } for (int i = 0; i < 2; ++i) ; }
Fb_00bafa54<char> fin_00bafa54(noinit_00bafa54), fout_00bafa54(noinit_00bafa54); In_00bafa54<char> cin_00bafa54(noinit_00bafa54); Os_00bafa54<char> cout_00bafa54(noinit_00bafa54); Fb_00bafa54<char> ferr_00bafa54(noinit_00bafa54); Os_00bafa54<char> cerr_00bafa54(noinit_00bafa54), clog_00bafa54(noinit_00bafa54);
W_00bafa54::W_00bafa54() { bool d; { Lk_00bafa54 k(2); if (0 <= g_0141e3b8) { ++g_0141e3b8; d = false; } else { g_0141e3b8 = 1; d = true; } } if (d) { new (&fin_00bafa54) Fb_00bafa54<char>(&g_01435080[0]); new (&fout_00bafa54) Fb_00bafa54<char>(&g_01435080[1]); new (&cin_00bafa54) In_00bafa54<char>(&fin_00bafa54, true); new (&cout_00bafa54) Os_00bafa54<char>(&fout_00bafa54, true); cin_00bafa54.tie(&cout_00bafa54); new (&ferr_00bafa54) Fb_00bafa54<char>(&g_01435080[2]); new (&cerr_00bafa54) Os_00bafa54<char>(&ferr_00bafa54, true); cerr_00bafa54.tie(&cout_00bafa54); cerr_00bafa54.setf(2); new (&clog_00bafa54) Os_00bafa54<char>(&ferr_00bafa54, true); clog_00bafa54.tie(&cout_00bafa54); } }
// as ._ZN10W_00bafa54D2Ev 00baf094
// as ._ZN10W_00bafa54D1Ev 00baf2b4
// as ._ZN10W_00bafa54C2Ev 00baf4d4
// as ._ZN10W_00bafa54C1Ev 00bafa54
// as ._Z41__static_initialization_and_destruction_0ii 00baffd4
// as ._Z41__static_initialization_and_destruction_1ii 00baf054
// as ._GLOBAL__D_stub_00baf054_a 00bb0968
// as ._GLOBAL__I_stub_00baf054_a 00bb09a8
