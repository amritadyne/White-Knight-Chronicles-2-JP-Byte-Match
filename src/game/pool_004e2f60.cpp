#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00166c08(void*, int, int); void fn_00166768(void*, int); void fn_00c2aab0(void*, K, void*); void fn_00c2aa38(void*, K, void*); void fn_00bd73d8(void*, K, void*); void fn_01056574(void*); }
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
#define TG 22
#define DD(N, f) inline void N##1(void*& p, const K& k) { f(p, k, p); } inline void N##2(void*& p) { f(p, K(TG), p); p = 0; } inline void N##3(void*& p) { if (p) { f(p, K(TG), p); p = 0; } } inline void N##4(void*& p, int t) { if (p) { f(p, K(t), p); p = 0; } }
#define EE(N, f, p) if (p) { f(p, K(TG), p); p = 0; }
#define FF(p, n) if (p) { FR(TG, p, n); p = 0; }
inline void F_2(void*& p, u32 n) { fn_0002b8ec(K(TG), p, n); p = 0; } inline void F_3(void*& p, u32 n) { if (p) F_2(p, n); }
DD(D1, fn_00c2aab0) DD(D2, fn_00c2aa38) DD(D3, fn_00bd73d8)
struct G { int a; void* s; }; extern G* g_014fae3c;
struct CEventExecutor { virtual ~CEventExecutor(); virtual void k(); u32 a : 6; bool on : 1; u32 b : 25; char p[24]; void* v; void* c; void* d; char q[4]; int z; char r[24]; float y; char s[8]; void* w; char t[8]; void* x; void stop() { if (on) { void* s = g_014fae3c->s; fn_00166c08(s, 5, 0); fn_00166768(s, 5); on = 0; } } void operator delete(void* p) { fn_01056574(p); } };
CEventExecutor::~CEventExecutor() { stop(); z = 0; y = 0; EE(D1, fn_00c2aab0, x) EE(D2, fn_00c2aa38, w) EE(D3, fn_00bd73d8, v) FF(c, 256) FF(d, 768) }

