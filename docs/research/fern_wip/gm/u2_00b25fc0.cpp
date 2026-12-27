#include "wkc2.h"
struct T20 { int a; int b; int c; int d; int e; }; struct Tn { u32 m_0; char* m_4; }; extern "C" { u32 fn_00b2efc0(void*); u32 fn_00b2efcc(void*); }
struct Nm { int z; u32 m_4; T20* at(u32 i) { u32 b = fn_00b2efc0(this); Tn* t = (Tn*)(b + m_4); return i < t->m_0 ? (T20*)(b + t->m_4 + i * 20) : 0; } T20* at2(u32 i) { u32 b = fn_00b2efc0(this); Tn* t = (Tn*)(b + m_4); if (t->m_0 <= i) return 0; return &((T20*)(b + t->m_4))[i]; } bool pos(u32 i) { u32 b = fn_00b2efc0(this); Tn* t = (Tn*)(b + m_4); if (t->m_0 <= i) return false; return ((T20*)(b + t->m_4))[i].a > 0; } void set(u32 i, u32 v) { u32 b = fn_00b2efcc(this); Tn* t = (Tn*)(b + m_4); if (t->m_0 > i) { T20* q = (T20*)(b + t->m_4); q += i; q->a = v; } } };
struct Ob { char z[8]; Nm m_8; };
void f(Ob* p, u32 i, u8 v) { p->m_8.set(i, v); }
// as ._Z1fP2Objh 00b25fc0
