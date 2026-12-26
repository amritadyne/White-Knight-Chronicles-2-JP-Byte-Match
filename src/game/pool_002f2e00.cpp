#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_0002c838(K, u32); void fn_003e0a8c(void*, int); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_002f0cc8, void*, int, int, int, int)
struct G3 { char p[264]; void* d; }; struct G2 { int x, y; G3* c; }; struct G { char p[108]; G2* a; }; extern G* g_014a54b8; struct A { char p[276]; s16 a; char q[52]; s16 b; };
#define S(n) extern "C" void n(int) __attribute__((noinline)); extern "C" void n(int) { asm(""); }
S(stub_002eb950)
S(stub_002eb75c)
S(stub_002eb22c)
S(stub_002eb178)
S(stub_002eb4d4)
S(stub_002eb100)
S(stub_002eb088)
S(stub_002ead20)
S(stub_002eab8c)
S(stub_002eac44)
S(stub_002ea7f0)
S(stub_002ea740)
S(stub_002eafec)
S(stub_002ea57c)
S(stub_002ea504)
extern "C" int fn_002f2e00(A* a) { fn_0002c838(K(17), 0x200000); a->a = 317; a->b = 4300; stub_002f0cc8(a, 1010, 0, 0, 5); stub_002eb950(2); stub_002eb75c(0); stub_002eb22c(0); stub_002eb178(0); stub_002eb4d4(0); stub_002eb100(0); stub_002eb088(0); stub_002ead20(2); stub_002eab8c(0); stub_002eac44(2); stub_002ea7f0(2); stub_002ea740(0); stub_002eafec(0); stub_002ea57c(2); stub_002ea504(0); G2* x = g_014a54b8->a; if (x && x->c && x->c->d) fn_003e0a8c(x->c->d, 0); return 1; }
