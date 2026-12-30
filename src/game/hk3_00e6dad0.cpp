#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void ac2(); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
struct hkBool { char v; hkBool(bool b) : v(b) {} hkBool(const hkBool& o) : v(o.v) {} operator bool() const { return v != 0; } };
template<class T> static inline void cpy(T* a, const T* b, int k) { for (int i = 0; i < k; i++) a[i] = b[i]; }
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; }
  Ar& operator=(const Ar& o) { if (cp() < o.n) { if (c >= 0) TM->dc(d, cp() * sizeof(T), 24); d = (T*)TM->ac(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } const int k = o.n; n = k; cpy(d, o.d, k); return *this; } };
struct O { u32 vt; u32 z; Ar<u32> a, b, c, d; u32 e, f; u8 g; void cp(const O& o) __asm__("xg"); };
void O::cp(const O& o) { a = o.a; d = o.d; b = o.b; c = o.c; e = o.e; f = o.f; g = o.g; }
// as .xg 00e6dad0
