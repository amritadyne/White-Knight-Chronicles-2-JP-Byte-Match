#include "wkc2.h"
extern "C" { void fn_0105af08(void*, unsigned long long); int fn_00b31d50(u32); void fn_00bcdc80(const char*); void fn_00b3227c(void*); void fn_0105af28(void*); void fn_0105b108(void*); void fn_0105b068(void*); }
struct T { int x[4]; u8 rc; int y[6]; u32 k; };
struct Mx { u8 l; inline void lk() { fn_0105af08(this, 0); } inline void ul() { fn_0105af28(this); } }; struct G { char x[1864]; Mx m; inline void fr(T* t) { m.lk(); if (!fn_00b31d50(t->k)) { fn_00bcdc80("x"); __asm__ volatile ("tw 31,1,1"); } m.ul(); fn_00b3227c(t); } }; G g;
static inline void CK(u8 b, const char* s) { if (!b) { fn_00bcdc80(s); __asm__ volatile ("tw 31,1,1"); } }
void f(T* t) { g.fr(t); }
// as ._Z1fP1T 00b2f3c0
