#include "wkc2.h"
#include <ppu_intrinsics.h>
#define TM hkThreadMemory__s_threadMemoryInstance
struct hkThreadMemory { void deallocateChunk(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread hkThreadMemory* TM; extern "C" void fn_00c86620(void*, int);
template<class T> struct Ar { T* d; int n; int c; Ar() {} ~Ar() { if ((c & 0x80000000) == 0) TM->deallocateChunk(d, (c & 0x3fffffff) * sizeof(T), 24); } T& operator[](int i) { return d[i]; } int sz() const { return n; }
  void pb(const T& t) { if (n == (c & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n++] = t; } void rm(int i) { n--; d[i] = d[n]; } };
template<class T, int N> struct In : Ar<T> { T s[N]; In() { this->d = s; this->n = 0; this->c = 0x80000000 | N; } };
struct V4f { vector float q; float& op(int i) { return ((float*)&q)[i]; } }; struct M3 { V4f a, b, c; V4f& co(int i) { return (&a)[i]; } float& e(int i, int j) { return co(j).op(i); } };
struct Mo { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void gi(M3& m) const; };
struct hkBool { char v; hkBool(bool b) : v(b) {} operator bool() const { return v != 0; } };
enum Mt { MN = -1, M0, MX = 100 }; struct Bo { u8 z[224]; u32 mo[2]; u8 mt; bool fx() const { return ty() == 5 || ty() == 4; } hkBool fy() const { return hkBool(ty() == 5) || hkBool(ty() == 4); } int fz() const { if (ty() == 5) return 1; if (ty() == 4) return 1; return 0; } Mo* mp() { return (Mo*)mo; } Mt ty() const { return (Mt)mt; } void si(const M3& m) __asm__("fn_00df68ac"); };
struct Co { u32 z[5]; Bo* a; Bo* b; };
static inline float mx(float a, float b) { return (float)__fsel(a - b, a, b); }
static inline float mxr(const float& a, const float& b) { return (float)__fsel(a - b, a, b); }
static inline float mm(M3& t) { return mx(t.e(0, 0), mx(t.e(1, 1), t.e(2, 2))); }
static inline float mn(float a, float b) { return (float)__fsel(a - b, b, a); }
float xg(Ar<Co*>& c, Bo* b, float h) __asm__("xg");
float xg(Ar<Co*>& c, Bo* b, float h) {
  In<Co*, 16> l;
  for (int i = c.sz() - 1; i >= 0; i--) { Co* e = c[i]; Bo* o; if (e->a == b) o = e->b; else if (e->b == b) o = e->a; else continue; if (!o) continue; c.rm(i); l.pb(e); }
  float m = 0, s = 0;
  for (int i = l.sz() - 1; i >= 0; i--) { Co* const e = l[i]; Bo* const o = e->a == b ? e->b : e->a; const float r = xg(c, o, h); s += r; m = mx(r, m); }
  if (!b->fy()) { M3 t; M3& tt = t; b->mp()->gi(tt);
  M3& w = t; float& x = w.e(0, 0); float& y = w.e(1, 1); float& z = w.e(2, 2); const float k = mx(x, mx(y, z));
  if (s == 0) return k;
  const float g = k * h;
  const float q = mx(mn(s, g), m);
  x = mx(x, q); y = mx(y, q); z = mx(z, q);
  b->si(t);
  return mx(mn(g, k + s), q); } return 0;
}
// as .xg 00f05c08
