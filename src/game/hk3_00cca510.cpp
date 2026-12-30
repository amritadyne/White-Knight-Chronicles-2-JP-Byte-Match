// A tree node owning its children.
#include "wkc2.h"
struct Fe_00cca510 { Fe_00cca510* n; }; struct Fl_00cca510 { Fe_00cca510* h; int c; void put(void* q) { Fe_00cca510* p = (Fe_00cca510*)q; c++; p->n = h; h = p; } void* get() { Fe_00cca510* const p = h; if (p) { c--; h = p->n; } return p; } }; struct Tk_00cca510 { u32 a[9]; int m_36; Fl_00cca510 m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void* gu(int r, int cl) __asm__("fn_00c8e418"); void* gs(int n, int cl) __asm__("fn_00c8fe78"); void fs(void* p) __asm__("fn_00c90708"); void dc(void* p, int n, int cl) __asm__("fn_00c8f930"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } void* ge(int r, int cl) { void* const p = m_40[r].get(); if (p) return p; return gu(r, cl); } }; extern __thread Tk_00cca510* tls_00bdd1b0_0;
#define TM tls_00bdd1b0_0
struct P_00cca510 { char* p; u32 z[3]; P_00cca510() : p(0) {} P_00cca510(char* q) : p(q) {} operator char*() const { return p; } };

struct Nd;
template <class T> struct Ar { T* d; int n; int c; int sz() const { return n; } T& operator[](int i) { return d[i]; } int cap() const { return c & 0x3fffffff; } void clear() { setSize(0); } void setSize(int k) { if (cap() < k) { const int q = 2 * cap(); rs(k < q ? q : k); } n = k; } void rs(int k) __asm__("fn_00c86700"); ~Ar() { clear(); if ((c & 0x80000000) == 0) TM->dc(d, cap() * sizeof(T), 24); } };
struct Nd { u32 z[12]; Ar<Nd*> ch; __attribute__((used)) inline ~Nd(); void operator delete(void* p) { Tk_00cca510& m = *TM; m.fe(5, p, 28); } };
__attribute__((used)) inline Nd::~Nd() { for (int i = 0; i < ch.sz(); i++) { if (ch[i]) delete ch[i]; } }
extern "C" void stub_00cca510(Nd* n) { n->~Nd(); }
// as ._ZN2NdD1Ev 00cca510
