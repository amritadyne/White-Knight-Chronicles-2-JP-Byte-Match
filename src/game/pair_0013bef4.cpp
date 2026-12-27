#include "wkc2.h"
#include "wkc2.h"
struct V { union { int i; const void* p; }; int pad; int a, b; V() : i(0), a(0), b(0) {} V(int x) : i(x), a(0), b(0) {} V(const void* x) : p(x), a(0), b(0) {} } __attribute__((aligned(16)));
struct P { const char* n; u16 t; V v; }; struct R { u16 sz; int id; int a, b; }; struct App { char z[86326]; char code[4]; }; struct Y8 { char p[284]; void* x; }; struct Y { char p[8]; Y8* y; }; struct G { char p[108]; Y* y; char q[32]; App* app; }; extern G* g_014a54b8; extern "C" { int fn_00138ec8(App*, const char*, P*, R*, int); u32 fn_003f4944(void*); }
extern "C" int fn_0013bef4(int id) { u32 k = fn_003f4944(g_014a54b8->y->y->x); if (!k) return 0; App* app = g_014a54b8->app; R r; r.sz = 34; r.id = id; r.a = 0; r.b = 0; P p[] = { { "i_app_id", 5, V() }, { "o_my_id", 6, V() }, { "b_auth_code", 9, V() }, { "d_now", 10, V() }, { "o_online_id", 3, V((int)(k + 3)) }, { 0, 0, V() } }; int h = fn_00138ec8(app, "gn_add_easy_friend", p, &r, 1); return (h == 0) ^ 1; }
