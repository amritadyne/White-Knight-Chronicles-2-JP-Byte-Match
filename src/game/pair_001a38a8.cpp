#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
#include "wkc2_vmath.h"
extern "C" extern "C" { static u8 __attribute__((noinline)) stub_0019fc94(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }struct B { int p; char q[108]; }; struct S { char p[176]; u32 n; u16* a; B* b; int z[2]; vm_mat4* m; }; extern "C" int fn_001a38a8(S* s, u32 i, u32* o, vm_mat4* m) { *o = 0; if (i >= s->n) return 0; *o = s->a[i]; if (!s->b[i].p) return 0; *m = s->m[i]; return NO(stub_0019fc94(s) == 0); }
