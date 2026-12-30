#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void ac2(); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
struct Sh { u8 z[12]; int ty; }; struct Bd { const Sh* sh; };
struct Fl { virtual void v0(); virtual void v1(); virtual hkBool ok(const Bd& a, const Bd& b) const; };
struct F4 { void* a; void* b; void* c; void (*cl)(const Bd& a, const Bd& b, const void* in, void* x, void* y); hkBool z; };
struct Dp { u8 z[416]; u8 t0[32][32]; u8 z1[1024]; F4 fn[64]; typedef void (*Cf)(const Bd&, const Bd&, const void*, void*, void*); Cf g(int a, int b) const { return fn[t0[a][b]].cl; } };
struct Q { u32 vt, z; const Fl* f; void* x; void* y; const Bd* a; int ta; u32 z1; const Dp* d; hkBool cl(u32 b_) __asm__("xg"); };
hkBool Q::cl(u32 b_) { const Bd& b = *(const Bd*)b_; const Sh* s = b.sh; if (!s || &b == a) return false; if (f->ok(*a, b)) { d->fn[d->t0[ta][s->ty]].cl(*a, b, &d, x, y); return true; } return false; }
// as .xg 00fdeae8
