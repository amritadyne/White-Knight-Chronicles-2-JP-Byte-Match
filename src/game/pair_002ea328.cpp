#include "wkc2.h"
static inline bool id(bool b) { return b; }
#define NO(x) (id(x) ? 0 : 1)
static inline int tst(u32 f, u32 m) { return f & m; }
static inline bool iz(int x) { return x == 0; }
static inline bool eq(int a, int b) { return a == b; }
static inline bool ne(int a, int b) { return a != b; }
static inline bool tb(u32 f, u32 m) { return (f & m) != 0; }
extern "C" struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual u8 a(); virtual void v20(); virtual u8 b(); }; struct G { char p[44]; V* v; }; struct Q { char p[13008]; u16 h : 12, f : 1, l : 3; }; struct H { char p[64]; Q* q; }; extern G* g_002ea328_0; extern H* g_002ea328_1; extern "C" { void* fn_000e1ec8(); u8 fn_000e21dc(void*); u8 fn_000e1e6c(void*); } extern "C" int fn_002ea328() { V* v = g_002ea328_0->v; if (v && v->a() && !v->b()) { void* p = fn_000e1ec8(); if (p) { if (!fn_000e21dc(p)) return 0; return NO(fn_000e1e6c(p) == 0); } } return g_002ea328_1->q->f; }

