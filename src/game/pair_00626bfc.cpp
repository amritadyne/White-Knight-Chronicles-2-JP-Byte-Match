#include "wkc2.h"
#include "wkc2.h"
struct K { int a, b, c, d; }; extern K g_014a54cc; struct A5 { const char* n; int l; int t; u32 v; }; struct AA { A5 e[2]; K k; }; extern const char g_011e29d8[], g_011e29d0[], g_011e29e0[], g_011e29e8[], g_011e2a08[]; extern "C" void fn_0007a2cc(void*, const char*, AA*, int, int, char, char, char);
extern "C" void fn_00626bfc(void*, void* o, u32 a, u32 b) { AA t; t.e[0].l = 6; t.e[0].n = g_011e29d8; t.e[0].v = a; (t.e + 0)->t = 2; t.e[1].n = g_011e29e0; t.e[1].l = 6; t.e[1].t = 2; t.e[1].v = b; t.k = g_014a54cc; fn_0007a2cc(o, g_011e2a08, &t, 0, 0, 123, 125, 58); }
