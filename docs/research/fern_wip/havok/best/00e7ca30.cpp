#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct Fe { Fe* m_n; }; struct Rw { Fe* h; int n; };
struct TM_ { u32 p[9]; int m_24; Rw m_28[40]; void* ga(int r, int c) __asm__("fn_00c8e418"); void put(int r, void* p, int c) __asm__("fn_00c8e590"); void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930");
  void* gt(int r, int c) { Rw& w = m_28[r]; Fe* p = w.h; if (p) { w.n--; w.h = p->m_n; return p; } return ga(r, c); }
  void fr(int r, void* p, int c) { if (m_28[r].n >= m_24) { put(r, p, c); } else { Rw& w = m_28[r]; w.n++; Fe* f = (Fe*)p; f->m_n = w.h; w.h = f; } } };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
extern "C" void rsf(void*, int, int) __asm__("fn_00c86700");
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
 void ia(int i, int c) { const int m = n, k = m + c; rv(k); cp(d + i + c, d + i, m - i); n = k; } static void cp(T* e, const T* const& s, int n) { for (; --n >= 0;) e[n] = s[n]; }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Ck { int m_0; int p[3]; void* operator new(__SIZE_TYPE__) { return TM->gt(11, 32); } void operator delete(void* p) { TM->fr(11, p, 32); } Ck() : m_0(0) {} char* bg() { return (char*)(this + 1); } char* en() { return (char*)((u32)this + (m_0 + 16)); } };
struct At { u8 ty; u8 b, c; u8 sz; int nq() const { return sz >> 4; } };
struct Wa { u32 w[8]; };
extern "C" char* wrp(Wa* a, At* t, void* r) __asm__("fn_00e7abb0");
static inline void cqq(V4* a, const V4* b, int n) { do { *a++ = *b++; } while (--n > 0); }
static inline void cq(void* d, const void* s, int n) { const V4* b = (const V4*)s; V4* a = (V4*)d; do { *a++ = *b++; } while (--n > 0); }
static inline void out_(const char* in, char* out) { cq(out, in, ((const At*)in)->nq()); }
static inline Ck* nk() { int* p = (int*)TM->gt(11, 32); *p = 0; return (Ck*)p; }
struct Cl { Ar<Ck*> m_0; };
extern "C" void fn_00e7ca30(Cl* c, const Wa* a) { Ar<Ck*>& ch = c->m_0;
  Ck* src = ch[0]; char* end = src->en(); Ck* dst = nk(); char* in = src->bg(); int rd = 1, wr = 0; Ck* sp = 0; char* out = dst->bg();
  for (;;) {
    cq(out, in, ((At*)in)->nq()); At* o = (At*)out; in += ((At*)in)->sz; Wa w = *a;
    { int hs; switch (o->ty & 0xf7) { case 2: case 3: case 6: hs = 16; break; case 4: case 5: hs = 32; break; case 1: hs = 0; break; default: hs = -1; } if (hs > 0) out = wrp(&w, o, out + hs); else if (hs == 0) out += 16; }
    if (in == end) { if (sp) delete sp; if (rd >= ch.n) break; sp = src; src = ch[rd++]; in = src->bg(); end = src->en(); }
    if (((At*)in)->sz + (out - dst->bg()) > 416) { dst->m_0 = out - dst->bg(); if (wr >= rd) { ch.ia(rd, 1); rd++; } ch.d[wr] = dst; if (!sp) { Ck* const q = nk(); sp = q; } dst = sp; sp = 0; wr++; out = dst->bg(); } }
  dst->m_0 = out - dst->bg(); { const int k = wr + 1; ch.rv(k); ch.n = k; } ch.d[wr] = dst; delete src; }
// as .fn_00e7ca30 00e7ca30
