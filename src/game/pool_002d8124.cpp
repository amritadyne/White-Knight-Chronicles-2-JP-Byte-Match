#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); struct T* fn_0002b45c(int); }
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
struct T { char p[40]; u32 n; char q[12]; u32 b; }; struct S { int x; u32 z; int n; }; extern S g_014f88c0;
extern "C" void fn_002d8124(void* q, u32 n) { if (q) { u32 p = (u32)q; g_014f88c0.z -= n; g_014f88c0.n--; u32 a = fn_0002b45c(8)->b; u32 b = fn_0002b45c(8)->n + a; u32 c = fn_0002b45c(7)->b; u32 d = fn_0002b45c(7)->n; if (p >= a && p < b) fn_0002b8ec(K(8), (void*)q, n); else if (p >= c && p < c + d) fn_0002b8ec(K(7), (void*)q, n); } }
