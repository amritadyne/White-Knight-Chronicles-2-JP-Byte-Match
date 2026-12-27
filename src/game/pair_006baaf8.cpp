#include "wkc2.h"
#include "wkc2.h"
struct V { union { int i; const void* p; }; int pad; int a, b; V() : i(0), a(0), b(0) {} V(int x) : i(x), a(0), b(0) {} V(const void* x) : p(x), a(0), b(0) {} } __attribute__((aligned(16)));
struct P { const char* n; u16 t; V v; }; struct R { u16 sz; int id; int a, b; }; 
extern "C" { static u32 __attribute__((noinline)) stub_006ac7a4(void* p0, const char* p1, P* p2, R* p3) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }
extern "C" u32 fn_006baaf8(void* s, int id, int a, const void* b, const void* c, int n) { P p[] = { { "i_app_id", 5, V() }, { "o_my_id", 6, V() }, { "b_auth_code", 9, V() }, { "d_now", 10, V() }, { "i_diary_id", 0, V(a) }, { "m_title", 1, V(b) }, { "m_content", (u16)(n > 0 ? 2 : 1), V(c) }, { 0, 0, V() } }; R r; r.sz = 27; r.id = id; r.b = 0; r.a = 0; return stub_006ac7a4(s, "gn_edit_diary_body", p, &r); }
