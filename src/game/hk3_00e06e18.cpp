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
struct Rf { void ar() __asm__("fn_00c91ca4"); void rr() __asm__("fn_00c922e8"); }; struct Rp { Rf* p; void set(Rf* q) { if (q) q->ar(); if (p) p->rr(); p = q; } }; struct Hf { u8 v; void s2(int x) { v = x; } }; struct He : Hf { void operator=(int x) { v = x; } }; struct S9999 { float m_0; u32 m_4; }; struct S428 { u8 p0[51]; u8 m_51; u8 m_52; }; struct S124 { u8 p0[7616]; float m_7616; float m_7620; }; struct S116 { u8 p0[32]; float m_32; u8 p36[208]; u8 m_244; u8 m_245; u8 p246[2]; S9999* m_248; }; struct S8 { u8 p0[36]; float m_36; }; struct Ci { u8 p0[16]; W m_16; u32 m_32; float m_36; u8 m_40; He m_41; u8 p42[6]; W m_48; W m_64; u8 m_80; u8 m_81; u8 p82[2]; float m_84; Rp m_88; Rp m_92; float m_96; u32 m_100; float m_104; Rp m_108; u32 m_112; u8 m_116; u8 m_117; u8 p118[2]; float m_120; float m_124; u32 m_128; u32 m_132; u8 m_136; u8 p137[3]; float m_140; u8 p144[4]; u8 m_148; u8 m_149; u8 p150[2]; float m_152; u32 m_156; u8 m_160; u8 m_161; u8 m_162; u8 m_163; float m_164; float m_168; u32 m_172; u8 p176[4]; u32 m_180; float m_184; float m_188; float m_192; float m_196; u8 m_200; u8 m_201; u8 m_202; u8 p203[1]; u32 m_204; u8 m_208; u8 p209[3]; float m_212; }; struct Wo { u8 p0[8]; S8* m_8; u8 p12[4]; W m_16; u8 p32[48]; Rf* m_80; u8 p84[4]; int m_88; u8 m_92; u8 p93[23]; S116* m_116; Rf* m_120; S124* m_124; Rf* m_128; u8 p132[40]; u8 m_172; u8 p173[3]; u32 m_176; u8 p180[16]; u8 m_196; u8 p197[3]; float m_200; float m_204; u8 m_208; u8 m_209; u8 m_210; u8 p211[1]; float m_212; float m_216; u32 m_220; u32 m_224; int m_228; float m_232; float m_236; float m_240; float m_244; u8 p248[180]; S428* m_428; u8 p432[84]; float m_516; float m_520; u8 p524[84]; float m_608; u8 p612[176]; u32 m_788; u32 m_792; u8 p796[8]; u8 m_804; u8 m_805; u8 m_806; u8 m_807; u8 p808[8]; W m_816; W m_832; u32 m_848; u32 m_852; u32 m_856; u8 p860[4]; u8 m_864;  void gc(Ci& c_) const __asm__("xg"); }; void Wo::gc(Ci& c_) const { Ci& c = c_; c.m_16.q = m_16.q; c.m_32 = m_856; c.m_48.q = m_816.q; c.m_64.q = m_832.q; c.m_84 = m_116->m_32; c.m_88.set(m_120); c.m_92.set(m_128); c.m_40 = m_428 ? m_428->m_51 : 3; { He* h = &c.m_41; if (m_428) h->v = m_428->m_52; else h->v = 0; } c.m_80 = m_88 != 0; c.m_81 = m_92; c.m_96 = m_124->m_7616; c.m_104 = m_124->m_7620; c.m_140 = m_200; c.m_140 = m_204; c.m_148 = m_208; c.m_108.set(m_80); c.m_112 = m_848; c.m_100 = m_852; c.m_116 = m_864; c.m_117 = m_116->m_245; c.m_36 = m_608; c.m_120 = m_516; c.m_124 = m_520; c.m_128 = m_788; c.m_132 = m_792; c.m_136 = m_804; c.m_160 = m_805; c.m_161 = m_806; c.m_162 = m_807; c.m_152 = m_116->m_248->m_0; c.m_156 = m_116->m_248->m_4; c.m_149 = m_116->m_244; c.m_163 = m_210; c.m_168 = m_216; c.m_172 = m_220; c.m_180 = m_224; c.m_164 = m_212; c.m_184 = m_232; c.m_188 = m_236; c.m_192 = m_240; c.m_196 = m_244; c.m_200 = m_209; c.m_201 = m_228; c.m_212 = m_8->m_36; c.m_202 = m_196; c.m_208 = m_172; c.m_204 = m_176; }
// as .xg 00e06e18
