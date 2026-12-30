#include "wkc2.h"
struct Fe_00ca9c70 { Fe_00ca9c70* n; }; struct Fl_00ca9c70 { Fe_00ca9c70* h; int c; void put(void* q) { Fe_00ca9c70* p = (Fe_00ca9c70*)q; c++; p->n = h; h = p; } void* get() { Fe_00ca9c70* const p = h; if (p) { c--; h = p->n; } return p; } }; struct Tk_00ca9c70 { u32 a[9]; int m_36; Fl_00ca9c70 m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void* gu(int r, int cl) __asm__("fn_00c8e418"); void* gs(int n, int cl) __asm__("fn_00c8fe78"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } void* ge(int r, int cl) { Fl_00ca9c70& f = m_40[r]; void* p = f.h; if (p) { f.c--; f.h = ((Fe_00ca9c70*)p)->n; return p; } return gu(r, cl); } }; extern __thread Tk_00ca9c70* tls_00bdd1b0_0;
#define TM tls_00bdd1b0_0
struct P_00ca9c70 { char* p; u32 z[3]; P_00ca9c70() : p(0) {} P_00ca9c70(char* q) : p(q) {} operator char*() const { return p; } };
struct BO_00ca9c70 { BO_00ca9c70() {} virtual ~BO_00ca9c70(); virtual void f1(); }; struct RO_00ca9c70 : BO_00ca9c70 { u16 s; s16 c; RO_00ca9c70() : c(1) {} virtual ~RO_00ca9c70(); virtual void f2(); void ar() const __asm__("fn_00c91ca4"); };
struct QU_00ca9c70 : RO_00ca9c70 { void st(int n, void* out, u32 f) const __asm__("fn_00c97b60"); };
extern __thread Tk_00ca9c70* tm2 __asm__("tls_00bdd1b0_0"); extern __thread void* tmv __asm__("tls_00bdd1b0_0");
#define tm3 ((Tk_00ca9c70*)tmv)
typedef Tk_00ca9c70 TK2;
struct SB_00ca9c70 { u32 z[4]; SB_00ca9c70(int a, int b) __asm__("fn_00cb6e4c"); void ct(int a, int b) __asm__("fn_00cb6e4c"); void* operator new(__SIZE_TYPE__) { return tm3->ge(1, 1); } };
struct ST_00ca9c70 { u32 z[10]; ST_00ca9c70(int n) __asm__("fn_00cd8324"); void ct(int a) __asm__("fn_00cd8324"); void* operator new(__SIZE_TYPE__) { return tm3->ge(4, 22); } };
struct CI_00ca9c70 { QU_00ca9c70* q; int n; int sz; u32 f; };
struct JP_00ca9c70 : RO_00ca9c70 { JP_00ca9c70() {} virtual ~JP_00ca9c70(); virtual void j0(); };
struct SP_00ca9c70 : JP_00ca9c70 { QU_00ca9c70* m_8; int m_12; int m_16; bool m_20; u32 m_24; SB_00ca9c70* m_28; u32 z32; ST_00ca9c70* m_36[8]; SP_00ca9c70(const CI_00ca9c70& ci); virtual ~SP_00ca9c70(); virtual void p0(); };
SP_00ca9c70::SP_00ca9c70(const CI_00ca9c70& ci) : m_20(false) { m_24 = ci.f; m_28 = new SB_00ca9c70(0, 1000); for (int i = 0; i < ci.n; i++) { __asm__(""); m_36[i] = new ST_00ca9c70(ci.sz); } m_8 = ci.q; m_8->ar(); const int k = ci.n; m_12 = k; m_16 = k; char b[16]; m_8->st(k, b, m_24); }
// as ._ZN11SP_00ca9c70C2ERK11CI_00ca9c70 00ca9c70
// as ._ZN11SP_00ca9c70C1ERK11CI_00ca9c70 00caa088
