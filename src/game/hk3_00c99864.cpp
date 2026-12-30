#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct RO { u32 vt; u16 ms, rc; void rr() const __asm__("fn_00c922e8"); void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 27); c->ms = n; return c; } void operator delete(void*); };
struct Rd { virtual void v0(); u16 ms, rc; void rr() const __asm__("fn_00c922e8"); void* operator new(__SIZE_TYPE__ n) { RO* c = (RO*)TM->ac(n, 27); c->ms = n; return c; } void operator delete(void*);
 virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual hkBool ok() const; };
struct Fr : Rd { u32 a[3]; Fr(const char* n) __asm__("fn_00ca49cc"); };
struct Bf : Rd { u32 a[7]; Bf(Rd* r, int n) __asm__("fn_00ca3be0"); };
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->dc(d, (c & 0x3fffffff) * sizeof(T), 24); } };
extern const char* (*g_01432e14)(const char* n, Ar<char>& b);
extern "C" Rd* xg(void* th, const char* n);
Rd* xg(void* th, const char* n) { Ar<char> b; Rd* r = new Fr(g_01432e14(n, b)); if (!r->ok()) { Rd* q = new Bf(r, 4096); r->rr(); r = q; } return r; }
// as .xg 00c99864
