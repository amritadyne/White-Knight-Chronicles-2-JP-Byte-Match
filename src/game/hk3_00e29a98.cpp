#include "wkc2.h"
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct Mm { virtual void v0(); virtual void v1(); virtual void ab(void** out, int n, int size, int cls); };
extern Mm* g_01557290;
struct Rp { int o; Rp() {} Rp(const void* p, const void* b) { o = (int)p - (int)b; } void set(const void* p) { o = (int)((const char*)p - (const char*)this); } };
struct Bg { Rp of; int sz; int cap; int z; void in(void* p, int c) { of.set(p); sz = 0; cap = c; } };
struct Bf { int a, b, c, d; Bg g; Bf() {} Bf(int c) { g.in(this + 1, c); } void* operator new(__SIZE_TYPE__, void* p) { return p; } };
struct Pt { Bf* p; Pt& operator=(Bf* q) { p = q; return *this; } operator Bf*() const { return p; } Bf* operator->() const { return p; } };
struct Hx { int n0; int n; int sz; Bf** ga() { return (Bf**)(this + 1); } Bf*& at(int i) { return ga()[i]; } static int gs(int n) { return (s16)n * 4 + 12; } };
Hx* mk(int n, int cap) __asm__("xg");
Hx* mk(int n, int cap) {
 Hx* h = (Hx*)TM->ac(Hx::gs(n), 4); int bs = cap * 16; int es = bs + 32; h->n = n; h->n0 = n; h->sz = es; Bf** r = (Bf**)(h + 1);
 if (n <= 3) { for (int i = 0; i < n; i++) { Bf* b = (Bf*)TM->ac(es, 4); r[i] = b; ((Bg*)((u32)b + 16))->in((void*)((u32)b + 32), bs); } }
 else { g_01557290->ab((void**)r, n, es, 4); for (int i = 0; i < n; i++) { Bf* b = r[i]; ((Bg*)((u32)b + 16))->in((void*)((u32)b + 32), bs); } }
 return h; }
// as .xg 00e29a98
