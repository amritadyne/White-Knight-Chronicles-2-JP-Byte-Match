#include "wkc2.h"
template<class T> struct IL { u32 v; IL() {} IL(T* p) : v((u32)p) {} operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
struct G { char p[144]; void* m; }; struct S { char p[304]; int k; char q[117]; u8 a, b; }; extern "C" { extern G* g_0012d6a4_0; void fn_00133390(void*, void*); int fn_0013166c(void*, void*); void* fn_001393ac(void*, void*); int fn_0013b6ac(void*, int, int); }
extern "C" {
extern "C" void fn_0012d6a4(S* s, void* a, u32 k) { void* m = g_0012d6a4_0->m; if (k) s->b = 0; else { int r = fn_0013166c(m, a); if (s->k != r) { fn_00133390(m, a); return; } IL<void> t = fn_001393ac(m, a); if (!t) { fn_00133390(m, a); return; } if (!fn_0013b6ac(t, 0, 0)) s->b = 1; else s->b = k; } s->a = 0; fn_00133390(m, a); }
}
