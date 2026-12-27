extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b5d1ec> struct Ar_00b5d1ec { T_00b5d1ec* d; int n; int cap; T_00b5d1ec& operator[](int i) { return d[i]; } };
struct S_00b5d1ec { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual u32 get(u16); };
struct Q_00b5d1ec { int z[2]; u32 v; };
struct T_00b5d1ec { int z[14]; Q_00b5d1ec* q; };
extern "C" { bool fn_00ae4d4c(void*, u16*, u16*, u16*); void fn_00ae4e2c(void*, u16); u32 fn_00b63da8(u32); }
extern "C" void fn_00b5d1ec(T_00b5d1ec* t, S_00b5d1ec* s) { u16 k, a, b; while (fn_00ae4d4c(s, &k, &a, &b)) { if (k == 3) { u32 v = s->get(b); t->q->v = fn_00b63da8(v); } else fn_00ae4e2c(s, b); } }
// as .fn_00b5d1ec 00b5d1ec
