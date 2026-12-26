#include "wkc2.h"
extern "C" void stub_any();
extern "C" u32 fn_00bc5b00(void*, u32);
extern "C" u32 fn_00bc4c20(void*);
extern "C" void* fn_00c1b140(void*);
extern "C" void fn_00c1b0a8(void*, void*);
#include "wkc2_ref.h"
struct Nd { u32 key; Ref<2> r; Nd* next; void* operator new(__SIZE_TYPE__, void* p) { return p; } };
struct Al { char a[16]; char f[4]; void* get() { return fn_00c1b140(f); } void put(void* p) { fn_00c1b0a8(f, p); } }; extern Al g_014ef410;
struct A { u32 a; Nd* head; };
static inline char* at(RefItem& i) { return (char*)(*(int*)i.a.p + i.k); }
extern "C" int fn_002d358c(A* t, u32 k, Ref<2>& out, u16* idx) { Nd* n = t->head; for (; n; n = n->next) { Ref<2>& x = n->r; char* m = at(x.p->e[0]); u32 i = fn_00bc5b00(m, k); if (i < fn_00bc4c20(m)) { out = x; *idx = i; return 1; } } return 0; }
