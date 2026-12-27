#include "wkc2.h"
struct T20_00b25fc0 { int a; int b; int c; int d; int e; }; struct Tn_00b25fc0 { u32 m_0; char* m_4; }; extern "C" { u32 fn_00b2efc0(void*); u32 fn_00b2efcc(void*); }
struct Nm_00b25fc0 { int z; u32 m_4; T20_00b25fc0* at(u32 i) { u32 b = fn_00b2efc0(this); Tn_00b25fc0* t = (Tn_00b25fc0*)(b + m_4); return i < t->m_0 ? (T20_00b25fc0*)(b + t->m_4 + i * 20) : 0; } T20_00b25fc0* at2(u32 i) { u32 b = fn_00b2efc0(this); Tn_00b25fc0* t = (Tn_00b25fc0*)(b + m_4); if (t->m_0 <= i) return 0; return &((T20_00b25fc0*)(b + t->m_4))[i]; } bool pos(u32 i) { u32 b = fn_00b2efc0(this); Tn_00b25fc0* t = (Tn_00b25fc0*)(b + m_4); if (t->m_0 <= i) return false; return ((T20_00b25fc0*)(b + t->m_4))[i].a > 0; } void set(u32 i, u32 v) { u32 b = fn_00b2efcc(this); Tn_00b25fc0* t = (Tn_00b25fc0*)(b + m_4); if (t->m_0 > i) { T20_00b25fc0* q = (T20_00b25fc0*)(b + t->m_4); q += i; q->a = v; } } };
struct Ob_00b25fc0 { char z[8]; Nm_00b25fc0 m_8; };
void f_00b25fc0(Ob_00b25fc0* p, u32 i, u8 v) { p->m_8.set(i, v); }
// as ._Z10f_00b25fc0P11Ob_00b25fc0jh 00b25fc0
