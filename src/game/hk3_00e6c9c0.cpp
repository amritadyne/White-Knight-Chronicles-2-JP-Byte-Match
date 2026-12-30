#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void ac2(); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
struct hkBool { char v; hkBool(bool b) : v(b) {} hkBool(const hkBool& o) : v(o.v) {} operator bool() const { return v != 0; } };
struct RO { virtual ~RO() {} virtual void v2(); u16 ms, rc; RO() : rc(1) {} };
typedef vector float V4; struct St { V4 a[9]; }; struct Wd { u8 z[116]; const St* ci; };
struct F0 : RO { virtual ~F0() {} };struct Fi : F0 { Fi() {} V4 x; virtual void v2(); virtual ~Fi() {} };
struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void ap(const void* t, u32 k, const St& s, Fi& f); };
struct En { Ob* o; u32 k; }; struct Ar { En* d; int n; int c; };
struct T { u8 z[8]; Wd* w; u8 z1[4]; u8 cd[320]; Ar a; void ap() __asm__("xg"); };
void T::ap() { St s = *w->ci; Fi f; const Ar& w = a; for (int i = 0; i < w.n; i++) w.d[i].o->ap(cd, w.d[i].k, s, f); }
// as .xg 00e6c9c0
