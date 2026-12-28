#include "wkc2.h"
template<class T> struct IL { u32 v; IL() {} IL(T* p) : v((u32)p) {} operator T*() const { return (T*)v; } T* operator->() const { return (T*)v; } void operator=(T* p) { v = (u32)p; } T* operator++() { v += sizeof(T); return (T*)v; } T* operator++(int) { u32 o = v; v += sizeof(T); return (T*)o; } void operator+=(int n) { v += n * sizeof(T); } };
struct F { virtual void v0(); virtual void v1(); virtual void* mk(void*); }; struct E { u32 a, b; void* c; u32 d; void* e; u32 f; }; struct S { u32 z[2]; void* m; char p[1156]; E e[32]; };
extern "C" {
extern "C" int fn_00142820(S* s, u32 a, u32 b, F* c) { if (!a || !b || !c) return 0; for (int i = 0; i < 32; i++) { E* e = &s->e[i]; if (!e->a) { __builtin_memset(e, 0, 24); IL<void> r = ((void* (*)(void*))s->m)(c); e->e = r; if (!r) return 0; e->a = a; e->b = b; e->c = c; return 1; } } return 0; }
}
