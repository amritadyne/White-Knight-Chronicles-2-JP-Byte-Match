#include "wkc2.h"

struct S; extern "C" { void fn_00bc6180(S*, int); int fn_00bc60e0(S*); int fn_00bc60f0(S*, int); int fn_00bc61f0(S*); int fn_00bc62a0(S*, int); }
struct S { int L; inline S(int l) { fn_00bc6180(this, l); } inline int count() { return fn_00bc60e0(this); } inline int num(int i) { return fn_00bc60f0(this, i); } inline int none() { return fn_00bc61f0(this); } inline int ret(int i) { return fn_00bc62a0(this, i); } };
struct V; struct T { char p[64]; V* x; }; struct U { char p[48]; void* id; };
extern "C" { static __attribute__((noinline)) T* stub_00282d60(S* s) { T* r; __asm__ volatile ("" : "=r"(r) : "r"(s)); return r; }
static __attribute__((noinline)) U* stub_00280248(V* s, int i) { U* r; __asm__ volatile ("" : "=r"(r) : "r"(s), "r"(i)); return r; }
static __attribute__((noinline)) int stub_00280e80(void* s) { int r; __asm__ volatile ("" : "=r"(r) : "r"(s)); return r; }
extern "C" int fn_00283b0c(int a) { S s(a); T* t = stub_00282d60(&s); if (!t || s.count() <= 1) return s.none(); int i = s.num(1); U* u = stub_00280248(t->x, i); if (!u) return s.none(); return s.ret(stub_00280e80(u->id)); }
}

