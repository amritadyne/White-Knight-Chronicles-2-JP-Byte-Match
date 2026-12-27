#include "wkc2.h"
#include "wkc2.h"
struct V { union { int i; const void* p; }; int pad; int a, b; V() : i(0), a(0), b(0) {} V(int x) : i(x), a(0), b(0) {} V(const void* x) : p(x), a(0), b(0) {} } __attribute__((aligned(16)));
struct P { const char* n; u16 t; V v; }; struct R { u16 sz; int id; int a, b; }; struct App { char z[86326]; char code[4]; }; struct G { char z[144]; App* app; }; extern G* g_014a54b8; extern "C" int fn_00138ec8(App*, const char*, P*, R*, int);
struct S { char z[276]; int h; };
extern "C" int fn_0012d49c(S* s, int a, int b) { App* app = g_014a54b8->app; R r = { 40, 30001, 0, 0 }; P p[] = { { "i_app_id", 5, V() }, { "o_my_id", 6, V() }, { "b_auth_code", 9, V() }, { "d_now", 10, V() }, { "o_online_id", 6, V() }, { "i_friend_approve_wait", 0, V(1) }, { "i_req_pos", 0, V(a) }, { "i_req_cnt", 0, V(b) }, { 0, 0, V() } }; s->h = fn_00138ec8(app, "gn_get_friend_main", p, &r, 1); return (s->h == 0) ^ 1; }
