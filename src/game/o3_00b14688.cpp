extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b14688> struct Ar_00b14688 { T_00b14688* d; int n; int cap; T_00b14688& operator[](int i) { return d[i]; } };
struct S_00b14688 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual u32 rd(void*, u32); };
struct T_00b14688 { int z[4]; u32 a, b; };
extern "C" { bool fn_00ae4d4c(void*, u16*, u16*, u16*); void fn_00ae4e2c(void*, u16); }
extern "C" void fn_00b14688(void* x, S_00b14688* s, T_00b14688* q) { u16 k, b, a; u32 v; while (fn_00ae4d4c(s, &k, &a, &b)) { switch (k) { case 1: s->rd(&v, 4); q->a = v; break; case 2: s->rd(&v, 4); q->b = v; break; default: fn_00ae4e2c(s, b); } } }
// as .fn_00b14688 00b14688
