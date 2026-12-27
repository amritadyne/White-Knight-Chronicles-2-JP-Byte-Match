#include "wkc2.h"
struct V { union { int i; const void* p; }; int pad; int a, b; V() : i(0), a(0), b(0) {} V(int x) : i(x), a(0), b(0) {} V(const void* x) : p(x), a(0), b(0) {} } __attribute__((aligned(16)));
struct P { const char* n; u16 t; V v; }; struct R { u16 sz; int id; int a, b; }; struct App; struct G { char z[144]; App* app; }; extern G* g_014a54b8; extern "C" void* fn_00bcb400(App*, const char*, P*, R*, int);
extern "C" void* fn_008e05a0(void* s, int a, int b, int c) { R r = { 43, 50001, 0, 0 }; P p[] = { { "i_app_id", 5, V() }, { "o_my_id", 6, V() }, { "b_auth_code", 9, V() }, { "d_now", 10, V() }, { "i_rank_term", 0, V(a) }, { "i_req_pos", 0, V(b) }, { "i_req_cnt", 0, V(c) }, { 0, 0, V() } }; return fn_00bcb400(g_014a54b8->app, "gn_get_guild_ranking2", p, &r, 1); }
