#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
struct Mx_00ac0614 { int z[10]; }; extern "C" { void fn_00adecdc(Mx_00ac0614*); void fn_00adec30(Mx_00ac0614*); void fn_00adfe40(Mx_00ac0614*); void fn_00adfd88(Mx_00ac0614*); void fn_00adfc28(Mx_00ac0614*); }
static inline int rd(const volatile int* p) { int v = *p; __asm__ volatile ("isync" : : : "memory"); return v; } static inline void wr(volatile int* p, int v) { __asm__ volatile ("lwsync" : : : "memory"); *p = v; }
struct At_00ac0614 { volatile int v; }; static inline int ra(const At_00ac0614* a) { u32 h__ = (u32)a; u32 v = ((const At_00ac0614*)h__)->v; __asm__ volatile ("isync" : : : "memory"); return v; }
struct Nn_00ac0614 { Nn_00ac0614* m_0; char z[120]; At_00ac0614 m_124; char y[12]; char m_140[4]; }; struct Pp_00ac0614 { char z[152]; Mx_00ac0614 m_152; char y[124]; Nn_00ac0614* m_316; };
int f_00ac0614(Pp_00ac0614* p, const char* n) { fn_00adecdc(&p->m_152); Nn_00ac0614* s; for (s = p->m_316; s; s = s->m_0) if (strcmp(s->m_140, n) == 0) break; int r; if (__builtin_expect(s != 0, 0)) r = ra(&s->m_124); else r = 0; fn_00adec30(&p->m_152); return r; }
// as ._Z10f_00ac0614P11Pp_00ac0614PKc 00ac0614
