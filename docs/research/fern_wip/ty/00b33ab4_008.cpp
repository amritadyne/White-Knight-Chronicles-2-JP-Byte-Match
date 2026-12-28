// flags: -O2
#include "wkc2.h"
extern "C" { int lk(void*, u64) __asm__("fn_0105af08"); int ul(void*) __asm__("fn_0105af28"); }
struct M { u32 z[6]; }; struct G { M* m; G(M* p) : m(p) { lk(m, 0); } ~G() { ul(m); } }; struct E { u32 a; int b; u8 c; }; struct T { u32 n; int x; E* p; u32 y; int z[2]; u32 w; u32 r; M m; };
extern "C" u32 fn_00b33ab4(T* t, u32* a, u8* b, int* c) { lk(&t->m, 0); u32 v = 0; *a = 0; u32 k = (t->w + 1) % t->n; if (t->r != k) { E* e = t->p + k; *c = k; *a = t->y; u32 q = e->a; *b = e->c; v = q; e->c = 0; } ul(&t->m); return v; }
