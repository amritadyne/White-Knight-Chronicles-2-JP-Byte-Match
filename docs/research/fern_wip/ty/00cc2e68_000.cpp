// flags: -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"
struct Fe { Fe* n; }; struct Fl { Fe* h; int c; void put(void* q) { Fe* p = (Fe*)q; c++; p->n = h; h = p; } }; struct Tk { u32 a[9]; int m_36; Fl m_40[17]; void fu(int r, void* p, int cl) __asm__("fn_00c8e590"); void fs(void* p) __asm__("fn_00c90708"); void fe(int r, void* p, int cl) { if (m_40[r].c >= m_36) fu(r, p, cl); else m_40[r].put(p); } }; extern __thread Tk* tls_00bdd1b0_0 __attribute__((tls_model("local-exec")));
#define TM tls_00bdd1b0_0
 extern __thread void* tls_a __attribute__((tls_model("local-exec"))); struct TA { void* p; }; extern __thread TA tls_b __attribute__((tls_model("local-exec"))); static inline void*& ga() { return tls_a; } static inline void rl(void*& q) { if (q) { TM->fe(5, q, 28); } q = 0; } static inline void rl2() { if (tls_a) { TM->fe(5, tls_a, 28); } tls_a = 0; } 
struct S { void* m_0; u32 z[15]; u8 m_64; };
void f_00cc2e68(S* s) { if (s->m_0 && s->m_64) TM->fs(s->m_0); if (tls_a) TM->fe(5, tls_a, 28); tls_a = 0; }
