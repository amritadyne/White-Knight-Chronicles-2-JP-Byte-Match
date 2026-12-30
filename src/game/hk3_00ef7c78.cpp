#include "wkc2.h"
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void* ac(int n, int c) __asm__("fn_00c8f588"); void dc(void* p, int n, int c) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM;
typedef vector float V4;
struct Vv { V4 q; Vv() {} Vv(const Vv& o) : q(o.q) {} }; struct K2 { u8 y[16]; }; struct K1 { float tol; u8 y[12]; }; struct Ci { K2 a1, a2; K1 b_; K2 p, q, r; struct C1 { Vv a, b, c; } v; float& gt() { return b_.tol; } };
struct Pt { V4 a, b, c; };
template<class T> struct Ar { T* d; int n; int c; ~Ar() { if (c >= 0) TM->dc(d, (c & 0x3fffffff) * sizeof(T), 24); } };
template<class T, int N> struct In : Ar<T> { T i[N]; In() { this->d = i; this->n = 0; this->c = 0x80000000 | N; } };
struct Cb { float ed; Cb() { ed = 3.40282e+38f; } virtual ~Cb() {} virtual void ad(const Pt&) = 0; };
struct Cc : Cb { In<Pt, 8> h; Cc() { cl(); } void cl() { h.n = 0; ed = 3.40282e+38f; } virtual ~Cc() {} virtual void ad(const Pt&); };
struct Bo { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); };
struct Sm { u8 z[116]; const Ci* ci; };
struct W { u32 z; Sm* s; virtual void v0(); };
struct Ph { u8 z[12]; };
struct Wd { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(const Bo* b, const Ci& c); u32 z; Sm* s; };
struct Tt { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(Bo* b, Cb& c); u32 z[11]; Wd* w; u32 z1[9]; float a, b; void f(Bo* o) __asm__("xg"); };
void Tt::f(Bo* o) { o->v3(); Ci in = *w->s->ci; in.gt() += a + b; w->v17(o, in); Cc c; v4(o, c); }
// as .xg 00ef7c78
