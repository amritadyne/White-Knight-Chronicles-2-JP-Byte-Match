#include "wkc2.h"
template<class T> struct IL { u32 v; IL() {} IL(T* p) : v((u32)p) {} operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
struct G { char p[300]; u32 on; }; struct M { char p[312]; u32 id; }; struct S { char p[1856]; u32 h; }; extern "C" { extern G* g_002abf84_0; extern u32 g_002abf84_1; void fn_00bc4790(u32, u32); } extern "C" static bool __attribute__((noinline)) stub_002a9a3c(S* p0) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static M* __attribute__((noinline)) stub_002a98ac(S* p0) { M* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" static void __attribute__((noinline)) stub_002abd18(M* p0) { __asm__ volatile ("" : : "r"(p0)); }

extern "C" {
extern "C" void fn_002abf84(S* s) { IL<G> g = g_002abf84_0; if (!g || !g->on) return; if (!stub_002a9a3c(s)) return; M* m = stub_002a98ac(s); if (m) { u32* q = &m->id; if (*q == 0) { stub_002abd18(m); if (*q == 0) return; } } fn_00bc4790(g_002abf84_1, s->h); }
}
