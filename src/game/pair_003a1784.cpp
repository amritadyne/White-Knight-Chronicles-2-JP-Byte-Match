#include "wkc2.h"
struct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void v19(); virtual void v20(); virtual void v21(); virtual void v22(); virtual void v23(); virtual void v24(); virtual void v25(); virtual void v26(); virtual void v27(); virtual void v28(); virtual void v29(); virtual void v30(); virtual void v31(); virtual void v32(); virtual void* z(u32); }; extern "C" static V* __attribute__((noinline)) stub_003a16b0(void* p0, u32 p1) { V* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
extern "C" static V* __attribute__((noinline)) stub_003a14d8(void* p0, u32 p1, int p2) { V* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" static V* __attribute__((noinline)) stub_003a0ea4(void* p0, u32 p1) { V* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void* fn_003a1784(void* s, u32 a, u32 b) { V* v = stub_003a16b0(s, a); if (v) return v->z(b); v = stub_003a14d8(s, a, 1); if (v) return v->z(b); v = stub_003a0ea4(s, a); if (v) return v->z(b); return 0; }
}
