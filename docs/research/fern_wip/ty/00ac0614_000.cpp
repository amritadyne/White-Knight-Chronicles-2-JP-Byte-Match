// flags: -O2
#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
struct Mx { int z[10]; }; extern "C" { void fn_00adecdc(Mx*); void fn_00adec30(Mx*); void fn_00adfe40(Mx*); void fn_00adfd88(Mx*); void fn_00adfc28(Mx*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
struct At { volatile int v; }; static inline int ra(const At* a) { u32 h__ = (u32)a; u32 v = ((const At*)h__)->v; __asm__ volatile ("isync" : : : "memory"); return v; }
struct Nn { Nn* m_0; char z[120]; At m_124; char y[12]; char m_140[4]; }; struct Pp { char z[152]; Mx m_152; char y[124]; Nn* m_316; };
int f(Pp* p, const char* n) { fn_00adecdc(&p->m_152); Nn* s; for (s = p->m_316; s; s = s->m_0) if (strcmp(s->m_140, n) == 0) break; int r; if (__builtin_expect(s != 0, 0)) r = ra(&s->m_124); else r = 0; fn_00adec30(&p->m_152); return r; }
// as ._Z1fP2PpPKc 00ac0614
