#include "wkc2.h"
struct G { u8 z[152]; int a, b, c; }; extern G g_015090f8; struct H { H() {} const char* s; u32 n; int t; void* v; }; struct T4 { int a, b, c, d; }; extern const H g_014a54cc; extern "C" { u32 fn_00bc2f00(const char*); void fn_0007a2cc(char*, const char*, H*, int, int, int, int, int); }
extern "C" { static const char* __attribute__((noinline)) stub_006ae4f0(void* a0, u32 a1) { const char* r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1)); return r; } }
inline u32 ln(const char* s) { return s ? fn_00bc2f00(s) : 0; }
extern "C" void fn_006cd214(void* s, char* d, void* a, void* b) { const char* p; H h[3]; p = stub_006ae4f0(s, g_015090f8.a); h[0].s = p; h[0].v = 0; h[0].n = p ? fn_00bc2f00(p) : 0; h[0].t = 2; h[0].v = a; p = stub_006ae4f0(s, g_015090f8.b); h[1].s = p; h[1].v = 0; h[1].n = p ? fn_00bc2f00(p) : 0; h[1].t = 2; h[1].v = b; h[2] = g_014a54cc; fn_0007a2cc(d, stub_006ae4f0(s, g_015090f8.c), h, 0, 0, 123, 125, 58);}
