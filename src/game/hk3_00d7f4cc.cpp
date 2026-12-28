#include "wkc2.h"
struct Fe_00d7f4cc { Fe_00d7f4cc* n; }; struct Fl_00d7f4cc { Fe_00d7f4cc* h; int c; void put(void* q) { Fe_00d7f4cc* p = (Fe_00d7f4cc*)q; c++; p->n = h; h = p; } }; struct Tk_00d7f4cc { u32 a[9]; int m_36; Fl_00d7f4cc m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } }; extern __thread Tk_00d7f4cc* tls_00bdd1b0_0;
#define TM tls_00bdd1b0_0
 
extern "C" void fn_00c8f930(Tk_00d7f4cc*, void*, int, int);
struct R_00d7f4cc_00d7f4cc { virtual ~R_00d7f4cc_00d7f4cc() {} u16 sz, rc; };
struct E_00d7f4cc_00d7f4cc { u32 z[12]; }; struct A_00d7f4cc_00d7f4cc { E_00d7f4cc_00d7f4cc* d; int n; int c; ~A_00d7f4cc_00d7f4cc() { if (c >= 0) fn_00c8f930(TM, d, (c & 0x3fffffff) * sizeof(E_00d7f4cc_00d7f4cc), 24); } };
struct T_00d7f4cc_00d7f4cc : R_00d7f4cc_00d7f4cc { u32 z[2]; A_00d7f4cc_00d7f4cc m_16; virtual ~T_00d7f4cc_00d7f4cc(); void operator delete(void* p) { TM->fe(11, p, 32); } };
T_00d7f4cc_00d7f4cc::~T_00d7f4cc_00d7f4cc() {}
// as ._ZN19T_00d7f4cc_00d7f4ccD0Ev 00d7f4cc
