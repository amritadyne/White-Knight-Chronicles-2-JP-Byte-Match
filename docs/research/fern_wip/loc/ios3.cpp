#define GS_LIB
#define GS_GROW grow
#include "wkc2_gstring.h"
extern "C" { void fn_00b97664(int) ; void fn_00b975e8(int) ; }
struct Lk_00bae268 { Lk_00bae268(int k) { fn_00b97664(k); } ~Lk_00bae268() { fn_00b975e8(0); } };
struct Fc_00bae268 { virtual ~Fc_00bae268(); u32 r; void inc() { Lk_00bae268 k(0); if (r < (u32)-1) ++r; } Fc_00bae268* dec() { Lk_00bae268 k(0); if (0 < r && r < (u32)-1) --r; return r == 0 ? this : 0; } };
struct Lm_00bae268 : Fc_00bae268 { char m[64]; };
struct Lc_00bae268 { Lm_00bae268* p; Lc_00bae268(const Lc_00bae268& o) throw() : p(o.p) { p->inc(); } ~Lc_00bae268() throw() { if (p != 0) delete p->dec(); } Lc_00bae268& operator=(const Lc_00bae268& o) throw() { if (p != o.p) { delete p->dec(); p = o.p; p->inc(); } return *this; } };
struct Ld_00bae268 { Fc_00bae268* p; ~Ld_00bae268() throw() { if (p != 0) delete p->dec(); } };
struct Nt_00bae268 {};
extern "C" void* fn_00bb3234(__SIZE_TYPE__) throw();
inline void* operator new(__SIZE_TYPE__ n, const Nt_00bae268&) throw() { return fn_00bb3234(n); }
struct Ia_00bae268 { Ia_00bae268* nx; int ix; int lo; void* vp; Ia_00bae268(int i, Ia_00bae268* n = 0) : nx(n), ix(i), lo(0), vp(0) { } };
struct Ib_00bae268;
enum Ev_00bae268 { ev0, ev1, ev2 };
struct Fa_00bae268 { Fa_00bae268* nx; int ix; void (*fn)(Ev_00bae268, Ib_00bae268&, int); Fa_00bae268(int i, void (*f)(Ev_00bae268, Ib_00bae268&, int), Fa_00bae268* n) : nx(n), ix(i), fn(f) {} };
struct Ib_00bae268 { virtual ~Ib_00bae268() throw(); u32 sd; u32 st, ex, fl, pr, wi; Ia_00bae268* ar; Fa_00bae268* cl; Lc_00bae268* loc; void clear(u32 s, bool r); void setstate(int s, bool r = false) { if (s != 0) clear((int)st | s, r); } Ia_00bae268& find(int i); Lc_00bae268 imbue(const Lc_00bae268& l); Ib_00bae268& copyfmt(const Ib_00bae268& o); void call(Ev_00bae268 e); void reg(void (*f)(Ev_00bae268, Ib_00bae268&, int), int i); int& iword(int i) { return find(i).lo; } void*& pword(int i) { return find(i).vp; } void exceptions(int e) { ex = e & 23; clear(st, false); } void ad(); void tidy(); };
static Ib_00bae268* g_st[10]; static signed char g_op[10];
#define OP g_op
struct Fl_00bae268 : std::runtime_error { explicit Fl_00bae268(const Ss& m) : std::runtime_error(m) {} virtual ~Fl_00bae268() throw(); };
void Ib_00bae268::clear(u32 s, bool r) { st = s & 23; if ((st & ex) == 0) ; else if (r) throw; else if (st & ex & 4) throw Fl_00bae268(Ss("ios_base::badbit set", Ss::Gri())); else if (st & ex & 2) throw Fl_00bae268("ios_base::failbit set"); else throw Fl_00bae268("ios_base::eofbit set"); }
void Ib_00bae268::call(Ev_00bae268 e) { for (Fa_00bae268* q = cl; q != 0; q = q->nx) q->fn(e, *this, q->ix); }
void Ib_00bae268::tidy() { call(ev0); Ia_00bae268 *p, *q; for (p = ar; p != 0; p = q) { q = p->nx; delete p; } ar = 0; Fa_00bae268 *a, *b; for (a = cl; a != 0; a = b) { b = a->nx; delete a; } cl = 0; }
void Ib_00bae268::reg(void (*f)(Ev_00bae268, Ib_00bae268&, int), int i) { cl = new (*(Nt_00bae268*)0) Fa_00bae268(i, f, cl); }
struct Lj_00bae268 { int k; Lj_00bae268(int n) : k(n) { fn_00b97664(k); } ~Lj_00bae268() { fn_00b975e8(k); } };
void Ib_00bae268::ad() { fn_00b97664(2); sd = 0; while (++sd < 8) if (g_st[sd] == 0 || g_st[sd] == this) break; g_st[sd] = this; ++g_op[sd]; fn_00b975e8(2); }

static inline void dt(Ib_00bae268* const t) { if (t->sd != 0 && 0 < --OP[t->sd]) return; t->tidy(); delete (Ld_00bae268*)t->loc; }
Ib_00bae268::~Ib_00bae268() throw() { dt(this); }
Ia_00bae268& Ib_00bae268::find(int i) { static Ia_00bae268 sb(0, 0); Ia_00bae268 *p, *q; if (i < 0) { setstate(4); return sb; } for (p = ar, q = 0; p != 0; p = p->nx) if (p->ix == i) return *p; else if (q == 0 && p->lo == 0 && p->vp == 0) q = p; if (q != 0) { q->ix = i; return *q; } ar = new (*(Nt_00bae268*)0) Ia_00bae268(i, ar); return *ar; }
Lc_00bae268 Ib_00bae268::imbue(const Lc_00bae268& l)  { Lc_00bae268 o(*loc); *loc = l; call(ev1); return o; }
Ib_00bae268& Ib_00bae268::copyfmt(const Ib_00bae268& o)  { if (this != &o) { tidy(); *loc = *o.loc; fl = o.fl; pr = o.pr; wi = o.wi; Ia_00bae268* p = o.ar; for (ar = 0; p != 0; p = p->nx) if (p->lo != 0 || p->vp != 0) { iword(p->ix) = p->lo; pword(p->ix) = p->vp; } for (Fa_00bae268* q = o.cl; q != 0; q = q->nx) reg(q->fn, q->ix); call(ev2); exceptions((int)o.ex); } return *this; }
// as ._ZN11Ib_00bae268D2Ev 00bae118
// as ._ZN11Ib_00bae268D1Ev 00bae268
// as ._ZN11Ib_00bae268D0Ev 00badf98
// as ._ZN11Ib_00bae2682adEv 00badcb0
// as ._ZN11Ib_00bae2684callE11Ev_00bae268 00badb28
// as ._ZN11Ib_00bae2684tidyEv 00badbb0
// as ._ZN11Ib_00bae2683regEPFv11Ev_00bae268RS_iEi 00badc48
// as ._ZN11Ib_00bae2684findEi 00baebcc
// as ._ZN11Ib_00bae2685imbueERK11Lc_00bae268 00badd5c
// as ._ZN11Ib_00bae2687copyfmtERKS_ 00baedd4
// as ._ZN11Ib_00bae2685clearEjb 00bae3b8
