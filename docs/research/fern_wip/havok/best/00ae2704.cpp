#include "wkc2.h"
struct At { int a; int b; int c; int y; s64 d; int e; void st(const At& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; } void s2(const At& o) { a = o.a; d = o.d; e = o.e; b = o.b; c = o.c; } void s3(const At& o) { a = o.a; d = o.d; b = o.b; c = o.c; e = o.e; } void s4(const At& o) { d = o.d; a = o.a; e = o.e; b = o.b; c = o.c; } }; extern "C" { extern const At g_0153d210_; void fn_00ab6c68(void*); void fn_00c5f30c(void*); }
struct Tk { int m_0; u32 m_4; char* m_8; int m_12; At m_16; void* m_48; int m_52; s64 m_56, m_64, m_72; int m_80; int m_84; };
struct Nq { void* a; int b; };
static inline void np(Nq* n) { n->b = 0; n->a = 0; }
void f(Tk* p, void* q) { fn_00ab6c68(p); p->m_16.st(g_0153d210_); p->m_48 = q; np((Nq*)&p->m_48); p->m_12 = 0; p->m_8 = 0; p->m_56 = 0; p->m_64 = 0; p->m_72 = 0; p->m_80 = 0; p->m_80 = 0; p->m_84 = 0; fn_00c5f30c(p); p->m_48 = q; p->m_4 = 0x66682020; }
// as ._Z1fP2TkPv 00ae2704
