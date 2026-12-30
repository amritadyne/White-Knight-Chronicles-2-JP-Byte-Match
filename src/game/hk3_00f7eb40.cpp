#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void* a2(int n, int c) __asm__("fn_01057264"); };
extern __thread hkThreadMemory* TM;
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} void rsv(int k) __asm__("rsv_no"); };
struct RO { virtual ~RO() {} virtual void v2(); u16 ms, rc; RO() : rc(1) {} void operator delete(void*); };
struct Bf { u32 p; int n; u8 o; void st(u32 x) { o = x & 15; p = x & ~15; } void sz(int k) { n = (o + 15 + k) & ~15; } };
struct Me { u8 z[64]; u32 a; u8 z1[28]; int st, ls; u32 b; void g(int i, int n, Bf* o) const __asm__("xg"); };
void Me::g(int i, int n, Bf* o) const { o->st(b + a + i * st); o->sz(i == n - 1 ? ls : st); }
// as .xg 00f7eb40
