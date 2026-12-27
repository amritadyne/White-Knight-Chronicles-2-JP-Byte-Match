#include "wkc2.h"
struct E { char z[4]; const char* n; u8 ok; char z1[3]; void set(bool b) { ok = b; } }; extern "C" { struct Q9; void fn_0003dd04(Q9*); u8 fn_0003dda0(Q9*, int); void fn_0003f364(Q9*, const char*, const char*); extern char g_01429064[]; } struct Q9 { char z[528]; Q9() { fn_0003dd04(this); } bool ok(const char* s) { fn_0003f364(this, s, g_01429064); return fn_0003dda0(this, 0); } };
extern "C" void fn_003215b8(void* s, E* e, int n) { E* p = e; Q9 q; if (e && n) { for (int i = 0; i != n; i++, p++) { if (p->n && !q.ok(p->n)) p->ok = 1; else p->ok = 0; } } }
