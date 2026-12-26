#include "wkc2.h"
extern "C" int fn_00b31d50(void*);
static inline void CK(s8 b) { if (!b) __asm__ volatile ("tw 31,1,1"); }
struct E { int x[8]; int f32; int y; u32 f40, f44, f48; u8 b52; u8 z; }; struct G { s8 z; E e[32]; }; static inline E* bb(E* p, u32 i) { return p + i; } static inline E* b2(int* p, int i) { return (E*)(p + 1) + i; } static inline E* b3(u8 p, u8 i) { return (E*)(p + i * sizeof(E)); } extern G g __asm__("lbl_G");
struct O { u32 a, b, c, d, e; };
void f(u8 i, O* o) { CK(i <= 31); E* e = bb(g.e, i); CK(!fn_00b31d50(e)); u32 k = e->f48; o->a = e->f40; u8 d = e->f44; e->b52 = true; u32 b = e->f32; o->b = b; o->d = d; (o->c) = d; o->e = k; if (k == 2) o->d = 0x80000000 | d; }
// as ._Z1fjP1O 00b2e754
