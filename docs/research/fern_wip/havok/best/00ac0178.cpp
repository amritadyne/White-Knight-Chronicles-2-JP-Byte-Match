#include "wkc2.h"
extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }
extern "C" int fn_00bcdd80(const char*, const char*, u32);
struct Pp { char z[248]; int m_248; const char* m_252[8]; u32 m_284[8]; };
u32 f(Pp* p, const char* s) { u32 n = strlen(s); int k = p->m_248; for (int i = 0; i != k; i++) { u32 l = p->m_284[i]; if (n > l && fn_00bcdd80(p->m_252[i], s + (n - l), l) == 0) { n -= l; break; } } return n;{ } }
// as ._Z1fP2PpPKc 00ac0178
