#include "wkc2.h"
struct E { char p[12]; u32* v; char q[4]; }; struct T { int n; char p[20]; u32 a, b; int c; E* e; }; extern T* g_0048fa28_0; extern "C" { u32 fn_00041bd0(void*);
extern "C" int fn_0048fa28(void* a) { int ok = 0; if (g_0048fa28_0->e) if (g_0048fa28_0->b) if (g_0048fa28_0->a) { u32 r = fn_00041bd0(a); T* t = g_0048fa28_0; int k = t->n; t->n = k + 1; t->e[t->c - 1].v[k] = r; ok = 1; } return ok; } }
