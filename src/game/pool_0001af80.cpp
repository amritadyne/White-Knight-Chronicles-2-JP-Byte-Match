#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { int fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), K(t))) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
template<class T> inline T* Ai(int t, int n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
struct A { char p[25536]; void* v; u16 n; };
extern "C" int fn_0001af80(A* a, u16 n) { if (a->v) return 0; u32 z = n * 4; a->v = Al(K(6), z); if (!a->v) return 0; fn_00bc2f30(a->v, 0, (u16)n * 4); a->n = n; return 1; }
