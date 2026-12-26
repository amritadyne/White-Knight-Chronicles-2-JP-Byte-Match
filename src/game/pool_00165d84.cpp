#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); struct T* fn_0002b45c(int); void* fn_00bc2ee0(void*, const void*, u32); }
inline void* operator new(__SIZE_TYPE__ n, const K& k) throw() { return fn_0002baf8(n, k); }
#define NW(T, t) new (K(t)) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct T { char p[100]; int v; }; struct E { int a, b; }; struct A { char p[28]; int v; char q[11]; u8 m, n, c; };
extern "C" int fn_00165d84(void*, A* a, const E* s, u32 n, const E* t, u32 m) { if (!a) return 0; if (!((s && n) || (t && m))) return 0; u32 x = n * sizeof(E); u32 y = m * sizeof(E); char* p = (char*)AL(12, x + y); if (!p) return 0; a->v = fn_0002b45c(12)->v; fn_00bc2ee0(p, s, x); fn_00bc2ee0((char*)p + x, t, y); a->c = 0; a->m = m; a->n = n; return 1; }
