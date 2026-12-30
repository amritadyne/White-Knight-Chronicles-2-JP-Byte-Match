#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct TM_ { void* ac(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
extern "C" { void fn_00c867d0(void* a, int s, void* x, int n); }
static inline int np2(u32 k) { k--; k |= k >> 16; k |= k >> 8; k |= k >> 4; k |= k >> 2; k |= k >> 1; return k + 1; }
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } T& operator[](int i) { return d[i]; } T& bk() { return d[n - 1]; } int gs() const { return n; }
 void ra(int i) { n--; d[i] = d[n]; } void rc(int i) { n--; for (int j = i; j < n; j++) d[j] = d[j + 1]; } void pop() { n--; }
 void oc(int f) { const int k = np2(n + f); if (cp() >= k) fn_00c867d0(this, sizeof(T), 0, k); } };
enum CM { c0, c1, c2, c14 = 14 }; enum CB { b0, b14 = 14, b255 = 255 }; enum CS { d0, d14 = 14 } __attribute__((packed)); struct EN { u8 v; operator CB() const { return (CB)v; } };
struct Mg; struct Cl; struct En;
struct Pr { En* e; Cl* c; };
struct Cl { u8 z[80]; Ar<Pr> l; void rm(int i) { l.ra(i); } };
struct En { u8 cm, ty, nc, sz; u16 ix[2]; Mg* m; s8 q; u8 tr; Cl* a; Cl* b; float t; V4 s; };
struct Di; struct Fu { void* cr; void (*de)(En* e, void* d, Mg* m, void* o, Di& i); u32 z[14]; };
struct Di { u8 z[5808]; Fu f[16]; };
static inline void c16(void* d_, const void* s_, int n) { V4* d = (V4*)d_; const V4* s = (const V4*)s_; for (int i = n - 1; i >= 0; i--) *d++ = *s++; }
static inline void rme(Cl* c, int i) { Ar<Pr>* const l = &c->l; l->ra(i); if (i < c->l.n) { En* o = c->l.d[i].e; o->ix[o->a != c] = i; } l->oc(4); }
static inline void up(En* e, u16 i, u16 j) { e->a->l[i].e = e; e->b->l[j].e = e; }
struct Tk { u16 a, b, c; Ar<char*> s;
 En* la(int tr) { if (tr == 0) { const int k = b - 128; return (En*)(s[a - 1] + k); } else { const int k = c - 128; return (En*)(s.bk() + k); } }
 En* lb() { const int k = c - 128; return (En*)(s.bk() + k); } En* lc() { const int k = b - 128; return (En*)(s[a - 1] + k); } bool h2() const { return a < s.n; } bool h1() const { return s.n != 0; }
 void rl(int tr) { if (!tr) { b -= 128; char* p = s[a - 1]; if (b == 0) { a--; s.rc(a); b = 512; TM->de(p, 512, 40); } } else { c -= 128; if (c == 0) { char* p = s.bk(); s.pop(); c = 512; TM->de(p, 512, 40); } } s.oc(4); } };
static inline int gm(const En* e) { return e->cm; }
static inline void dst(Tk& t, En* e, Di& d, void* o) {
 const CB m = (CB)(int)e->cm; switch (m) { case 2: case 6: case 10: case 14: d.f[e->ty].de(e, (char*)e + 32, e->m, o, d); break; case 4: case 12: d.f[e->ty].de(e, (char*)e + 48, e->m, o, d); break; }
 rme(e->a, e->ix[0]); rme(e->b, e->ix[1]);
 const int tr = e->tr; En* l = t.la(tr); if (l != e) { c16(e, l, 8); up(e, e->ix[0], e->ix[1]); }
 t.rl(tr); }
void xg(Tk& t, Di& d, void* o) __asm__("xg");
void xg(Tk& t, Di& d, void* o) {  while (t.a < t.s.gs()) { dst(t, t.la(1), d, o); } while (t.s.gs()) { dst(t, t.la(0), d, o); } }
// as .xg 00e824c8
