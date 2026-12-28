#include "wkc2.h"
struct E { int st; char p[20]; int id; char q[92]; }; struct Q { char p[208]; E e[16]; }; struct S { u32 a, b; Q* q; }; extern "C" { extern char g_003f9578_0[]; int fn_000769b4(const char*, void*, int, int, int, int); }
extern "C" {
extern "C" E* fn_003f9578(S* s, void* k) { if (!k || !s->q) return 0; int id = fn_000769b4(g_003f9578_0, k, 0, -1, 0, 0); for (int i = 0; i < 16; i++) { E* e = &s->q->e[i]; if (e->id == id && e->st < 0) return e; } return 0; }
}
