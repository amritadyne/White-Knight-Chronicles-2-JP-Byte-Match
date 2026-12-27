#include "wkc2.h"
static inline bool id(bool b) { return b; }
extern "C" struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void* h(int); }; struct G { char p[156]; void* m; }; extern G* g_00659d30_0; extern "C" int fn_00238b28(void*, void*); extern "C" int fn_00659d30(V* v) { if (!v) return 1; return !id(fn_00238b28(g_00659d30_0->m, v->h(3)) != 0); }
