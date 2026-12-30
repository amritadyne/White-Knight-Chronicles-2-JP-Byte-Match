#include "wkc2.h"
struct Fe_x { Fe_x* n; }; struct Fl_x { Fe_x* h; int c; void put(void* q) { Fe_x* p = (Fe_x*)q; c++; p->n = h; h = p; } void* get() { Fe_x* const p = h; if (p) { c--; h = p->n; } return p; } }; struct Tk_x { u32 a[9]; int m_36; Fl_x m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void* gu(int r, int cl) __asm__("fn_00c8e418"); void* gs(int n, int cl) __asm__("fn_00c8fe78"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } static int row(int n) { return n <= 16 ? 1 : n <= 32 ? 2 : n <= 48 ? 3 : n <= 64 ? 4 : n <= 96 ? 5 : n <= 128 ? 6 : n <= 160 ? 7 : n <= 192 ? 8 : n <= 256 ? 9 : n <= 320 ? 10 : n <= 512 ? 11 : n <= 640 ? 12 : -1; } void* al(int n, int cl) { return ge(row(n), cl); } void* ge(int r, int cl) { Fl_x& f = m_40[r]; void* p = f.h; if (p) { f.c--; f.h = ((Fe_x*)p)->n; return p; } return gu(r, cl); } }; extern __thread Tk_x* tls_00bdd1b0_0;
#define TM tls_00bdd1b0_0
struct P_x { char* p; u32 z[3]; P_x() : p(0) {} P_x(char* q) : p(q) {} operator char*() const { return p; } };
#define CPY(a, b) fn_00bc8580(a, b, 512)
extern "C" void* fn_00bc8580(void*, const void*, __SIZE_TYPE__);
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Bl { int z; char y[508]; Bl() : z(0) {} void* operator new(__SIZE_TYPE__ n) { return TM->al(n, 32); } void operator delete(void*); };
struct Rr { static void rs(void* a, int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} int cap() const { return c & 0x3fffffff; } void rsv(int k) { if (cap() < k) { const int z = cap() * 2; Rr::rs(this, k < z ? z : k, sizeof(T)); } } void ss(int k) { rsv(k); n = k; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int sz() const { return n; } };
struct No { Ar<Bl*> a; Ar<No*> h; int m_24; int m_28; };
enum HR { OK, FL };
static inline Bl* mk() { Bl* const p = (Bl*)TM->al(512, 32); p->z = 0; return p; }
static inline Ar<Bl*>* loc(const Ar<Bl*>& o, const No& c) { char* const y = (char*)o[c.m_24] + 16; return (Ar<Bl*>*)(y + c.m_28); }
inline HR xg(const No& s, void* l, Ar<Bl*>& o) __asm__("xg");
inline __attribute__((used)) HR xg(const No& s, void* l, Ar<Bl*>& o) { o.ss(s.a.sz()); for (int i = 0; i < s.a.sz(); i++) { __asm__(""); o[i] = new Bl; CPY(o[i], s.a[i]); } const Ar<No*>& h = s.h; for (int i = 0; i < h.sz(); i++) { const No* const cp = h[i]; const No& c = *cp; Ar<Bl*>& x = *loc(o, c); new (&x) Ar<Bl*>; if (xg(c, l, x) == FL) return FL; } return OK; }
// as .xg 00f2df68
