#include "wkc2.h"
struct V { union { int i; const void* p; }; int pad; int a, b; V() : i(0), a(0), b(0) {} V(int x) : i(x), a(0), b(0) {} V(const void* x) : p(x), a(0), b(0) {} } __attribute__((aligned(16)));
struct P { const char* n; u16 t; V v; }; struct R { u16 sz; int id; int a, b; }; struct App; struct G { char z[144]; App* app; }; extern G* g_014a54b8; extern "C" int fn_00138ec8(App*, const char*, P*, R*, int);
extern "C" struct S { char z[332]; int h; }; extern "C" int fn_0012c2b4(S* s, int x) { App* app = g_014a54b8->app; R r = { 40, 30010, 0, 0 }; P p[] = { { "i_app_id", 5, V() }, { "o_my_id", 6, V() }, { "b_auth_code", 14, V() }, { "d_now", 15, V() }, { "i_guild_id", 0, V(x) }, { 0, 0, V() } }; s->h = fn_00138ec8(app, "gn_get_guild_top2", p, &r, 1); return (s->h == 0) ^ 1; }
