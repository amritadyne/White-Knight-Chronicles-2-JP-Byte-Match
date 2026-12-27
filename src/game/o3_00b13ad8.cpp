extern "C" void stub_any();
#include "wkc2.h"
template <class T_00b13ad8> struct Ar_00b13ad8 { T_00b13ad8* d; int n; int cap; T_00b13ad8& operator[](int i) { return d[i]; } };
struct S_00b13ad8 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual u32 get(u16); };
struct Q_00b13ad8 { void* h; u32 b, c; };
extern "C" { bool fn_00ae4d4c(void*, u16*, u16*, u16*); void fn_00ae4e2c(void*, u16); __attribute__((noinline)) void stub_00b21460(void*, u32, u32, u32); __attribute__((noinline)) u32 stub_00b212f8(void*, u32); }
extern "C" void fn_00b13ad8(void* t, S_00b13ad8* s, Q_00b13ad8* q) { void* h = q->h; u32 r = 0; u16 k, a, b; while (fn_00ae4d4c(s, &k, &a, &b)) { if (k == 3) { r = stub_00b212f8(h, s->get(b)); } else fn_00ae4e2c(s, b); } stub_00b21460(h, q->b, q->c, r); }
// as .fn_00b13ad8 00b13ad8
