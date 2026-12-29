#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  void pz(const T& t) { if (n == cap()) rm(sizeof(T)); int k = n; d[k] = t; n = k + 1; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
typedef vector unsigned int U4; typedef vector unsigned char B4; typedef vector int I4;
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline B4 pa_() { const B4 z = {4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}; return z; } static inline B4 pb_() { const B4 z = {8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}; return z; } static inline U4 sg_() { const U4 z = {0x80000000,0x80000000,0x80000000,0x80000000}; return z; }
#define pa pa_()
#define pb pb_()
#define sg sg_()
 struct Tb { U4 v[16]; }; extern const Tb mk_;
#define mk mk_.v
 static inline V4 kh_() { const V4 z = {-0.5f,-0.5f,-0.5f,-0.5f}; return z; }
#define kh kh_()
static inline U4 kw_() { const U4 z = {0,0,0,0xffffffff}; return z; }
#define kw kw_()

struct W; union UF { V4 q; float f[4]; int i[4]; };
static inline float fst(V4 e) { UF u; u.q = e; return u.f[0]; }
static inline V4 sp(float f) { UF u; u.f[0] = f; return vec_splat(u.q, 0); }
static inline V4 hsum(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }
struct W { V4 q; W() {} W(const W& o) : q(o.q) {} W& operator=(const W& o) { q = o.q; return *this; }
 inline void setf(float x, float y, float z, float w = 0.0f) { UF u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.i[3] = 0; q = u.q; } inline void zero() { q = ZERO(); } inline void sub(const W& a, const W& b) { q = vec_sub(a.q, b.q); } inline void add(const W& a, const W& b) { q = vec_add(a.q, b.q); }
 inline void mul4(const W& a, const W& b) { q = vec_madd(a.q, b.q, ZERO()); } inline void mul(const W& a, float f) { q = vec_madd(a.q, sp(f), ZERO()); }
 inline void crs(const W& a, const W& b) { const V4 X = vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO()); q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), X); }
 inline float dot3(const W& b) const { return fst(hsum(vec_madd(q, b.q, ZERO()))); } inline float len2() const { return dot3(*this); } inline float& at(int i) { return ((float*)&q)[i]; } inline const float& at(int i) const { return ((const float*)&q)[i]; }
 inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };
struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {} inline float get() const { return fst(v); } };
static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }
extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline V4 isq(V4 l) { const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, ZERO()); const V4 h = vec_madd(r, half_(), ZERO()); return vec_sel(vec_madd(vec_nmsub(l, rr, one_()), h, r), ZERO(), vec_cmpeq(ZERO(), l)); }
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; inline void ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } };
static inline void abs_(W& o, const W& a) { o.q = vec_andc(a.q, (V4)sg); }
static inline void setall(W& o, float f) { o.q = sp(f); }
static inline void tp(W& o, const Tf4& t, const W& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.col(0).q, t.col(3).q); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r; }
static inline W zv() { W z; z.zero(); return z; }
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } 
/* after momusdigital/fnv_decomp, hkpVehicleRayCastBatchingManager::buildAndAddCastJobs */
struct Hf { u32 z[8]; int ty; }; struct Wo { u32 z[29]; Hf* f; Hf* g; }; struct Sem; struct Jq; struct Cd { V4 q[5]; }; struct Rs { V4 q[5]; }; struct Jh { int n; u32 z[3]; }; struct Ve; struct Wc { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual int bd(const Ve* v, const Hf* f, int fs, Cd* c, Rs* r); }; struct Ve { u32 z[15]; Wc* c; };
struct Jb { u8 ty, st, sp; u16 sz; short af; Jb(u8 t, u8 s, u16 z) : ty(t), st(s), sz(z), af(-1) {} };
struct Qj : Jb { Sem* s; Jh* h; Qj(u8 st, u16 z) : Jb(0, st, z) {} };
struct Rj : Qj { int fl; Hf* in; int per; const Cd* c; int n; Rj(Hf* i, Jh* jh, const Cd* cs, int k, Sem* sm, int pr = 90) : Qj(3, 48) { in = i; h = jh; c = cs; s = sm; n = k; fl = 0; sp = 1; per = pr; h->n = 1 + (k - 1) / pr; } void sr() __asm__("fn_00fe1d00"); };
extern "C" int adj(Jq* q, Jb& j, int p) __asm__("fn_01057304");
struct Bt { Cd* c; Rs* r; u8* e; Jh* h; }; struct Ob { virtual ~Ob(); u32 m_4; }; struct Vb : Ob { Ar<Ve*> v; u16 nw; const Ar<Ve*>& gv() const { return v; }  inline int bc(const Hf* hf, int fs, Cd* c, Rs* r, u8* e) const { const Ar<Ve*>& v = gv(); const int nv = v.n; int tot = 0; tm("TtBuildCommands"); for (int i = 0; i < nv; i++) { Ve* const ve = v[i]; const int k = ve->c->bd(ve, hf, fs, c, r); if (k > 0) { e[i] = (u8)k; tot += k; c += k; r += k; } else { e[i] = 0; } } return tot; } static inline int AL(int n) { return (n + 15) & ~15; } void gx(char* b, int nj, Bt& o) const { const int n = nw; const int s1 = AL(n * sizeof(Cd)); const int s2 = AL(n * sizeof(Rs)); const int s3 = AL(v.n); o.c = (Cd*)b; o.r = (Rs*)(b + s1); o.e = (u8*)(b + s1 + s2); o.h = (Jh*)(b + s1 + s2 + s3); } };  struct Vm : Vb { inline int bk(const Hf* hf, int fs, Cd* c, Rs* r, u8* e) const { const Ar<Ve*>& v = gv(); const int nv = v.n; int tot = 0; tm("TtBuildCommands"); for (int i = 0; i < nv; i++) { Ve* const ve = v[i]; const int k = ve->c->bd(ve, hf, fs, c, r); if (k > 0) { e[i] = (u8)k; tot += k; c += k; r += k; } else { e[i] = 0; } } return tot; }  int sz(int n) const; void gb(char* b, int nj, Bt& o) const { const int n = nw; o.c = (Cd*)b; b += AL(n * sizeof(Cd)); o.r = (Rs*)b; b += AL(n * sizeof(Rs)); o.e = (u8*)b; b += AL(v.n); o.h = (Jh*)b; } static inline int AL(int n) { return (n + 15) & ~15; } int bd(const Wo* w, int fs, u32 nk, Jq* q, Sem* s, void* b); };
static inline long mi1(long a, long b) { return a < b ? a : b; } static inline int mi2(int a, int b) { return a > b ? b : a; } static inline int mi3(int a, int b) { return b < a ? b : a; } static inline int mi4(const int& a, const int& b) { return a < b ? a : b; } static inline int mi5(const int& a, const int& b) { return b < a ? b : a; }
static inline int bc(const Vb& vb, const Hf* hf, int fs, Cd* c, Rs* r, u8* e) { const Ar<Ve*>& v = vb.v; const int nv = v.n; int tot = 0; tm("TtBuildCommands"); for (int i = 0; i < nv; i++) { Ve* const ve = v[i]; const int k = ve->c->bd(ve, hf, fs, c, r); if (k > 0) { e[i] = (u8)k; tot += k; c += k; r += k; } else { e[i] = 0; } } return tot; }
int Vm::bd(const Wo* w, int fs, u32 nk, Jq* q, Sem* s, void* b_) { const Vb* const VQ = this; const int nj = nk; tm("TtBuildAndAddRaycastJobs"); Bt t; ((const Vb*)this)->gx((char*)b_, nj, t);  const int tot = ((const Vb*)this)->Vb::bc(w->g, fs, t.c, t.r, t.e);
const long m = tot < (int)nk ? tot : (int)nk; const int pj = tot / m; const int rem = tot % m; tm("Et"); { const Cd* c = t.c; Jh* h = t.h; for (int i = 0; i < m; i++) { const int k = pj + (i < rem ? 1 : 0); Rj j(w->f, h, c, k, s); j.sr(); adj(q, j, 1); c += k; h++; } } tm("Et"); return m; }
// as ._ZN2Vm2bdEPK2WoijP2JqP3SemPv 00f55ff8
