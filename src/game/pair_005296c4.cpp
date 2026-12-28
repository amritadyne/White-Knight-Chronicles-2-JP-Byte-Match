#include "wkc2.h"
template<class T> struct IP { u32 v; operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
struct M { char p[4284]; int k; }; struct R { char p[116]; void* a; IP<M> m; }; struct S { char p[1360]; char b[2232]; u8 k; }; extern "C" { extern R* g_005296c4_0; extern const char g_005296c4_1[]; void fn_00bc5350(M*, int, void*, int, u8, int); short fn_00bc53c0(void*); void fn_00bc53d0(void*, int); void fn_00bc5e80(void*, const char*, void*, int, int, u8, int, int, int); }
extern "C" {
extern "C" void fn_005296c4(S* s, int k) { if (k) { M* m = g_005296c4_0->m; if (m && !m->k) fn_00bc5350(m, 0, s->b, 0, s->k, 1); return; } void* a = g_005296c4_0->a; int t = fn_00bc53c0(a); if (t == 3) { fn_00bc53d0(a, 0); return; } if (t == 4) return; fn_00bc5e80(a, g_005296c4_1, s->b, 0, 0, s->k, 0, 1, 1); }
}
