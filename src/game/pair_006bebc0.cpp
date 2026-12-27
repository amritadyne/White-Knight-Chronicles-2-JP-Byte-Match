#include "wkc2.h"
#include "wkc2.h"
struct V { union { int i; const void* p; }; int pad; int a, b; V() : i(0), a(0), b(0) {} V(int x) : i(x), a(0), b(0) {} V(const void* x) : p(x), a(0), b(0) {} } __attribute__((aligned(16)));
struct P { const char* n; u16 t; V v; }; struct R { u16 sz; int id; int a, b; }; struct App { char z[86326]; char code[4]; }; struct G { char z[144]; App* app; }; extern G* g_014a54b8;
extern "C" { static u32 __attribute__((noinline)) stub_006ac7a4(void* p0, const char* p1, P* p2, R* p3) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }
extern "C" u32 fn_006bebc0(void* s, int id) { App* app = g_014a54b8->app; R r; r.sz = 27; r.id = id; r.a = 0; r.b = 1; P p[] = { { "i_app_id", 5, V() }, { "o_my_id", 6, V() }, { "b_auth_code", 14, V(app->code) }, { "d_now", 15, V() }, { 0, 0, V() } }; return stub_006ac7a4(s, "gn_sub_get_footprint_count", p, &r); }
