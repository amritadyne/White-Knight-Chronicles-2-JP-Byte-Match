#include "wkc2.h"
#include <altivec.h>
typedef vector float V; typedef vector unsigned int VU; typedef vector unsigned short VS;
struct V4_01022dc8 { V q; V4_01022dc8() {} V4_01022dc8(V a) { q = a; } V4_01022dc8(const V4_01022dc8& a) { q = a.q; } V4_01022dc8& operator=(const V4_01022dc8& a) { q = a.q; return *this; } float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } };
struct Bx_01022dc8 { V4_01022dc8 lo, hi; };
template <class T> struct Ar_01022dc8 { T* d; int n; int c; void push(const T& v) { if (n == (c & 0x3fffffff)) fn_010572f4(this, sizeof(T)); d[n++] = v; } static void fn_010572f4(void*, int) __asm__("fn_010572f4"); };
struct __attribute__((aligned(8))) Nd_01022dc8 { u32 w; union { u32 cnt; u16 s[2]; };
  float sp(int k, int a, const V4_01022dc8& e, const V4_01022dc8& o) const { return o(a) + e(a) * (s[k] / 65535.0f); } float sp2(int k, int a, const V4_01022dc8& e, const V4_01022dc8& o) const { float org = o(a), ext = e(a); return ext * (s[k] / 65535.0f) + org; }
  bool leaf() const { return (int)w >= 0; } bool empty() const { return w == 0x7fffffff; } int axis() const { return w & 3; } u32 off() const { return w & 0x7ffffffc; } };
struct Mk_01022dc8 { VU m[16]; }; extern const Mk_01022dc8 g_mask; extern const V g_scale;
union Kt_01022dc8 { u32 v; u8 c[4]; };
struct Pr_01022dc8 { u16 lo[3]; u16 kh; u16 hi[3]; u16 kl; static u32 gk(const u16* z) { return (u32)z[0] << 16 | z[4]; } static u32 gk2(const u16& a, const u16& b) { return (u32)a << 16 | b; } u32 key() const { return (u32)kh << 16 | kl; }
  static inline void uq(const u16* z_, Kt_01022dc8& key, V& mn, V& mx, const V4_01022dc8& e, const V4_01022dc8& o) { VS u = *(const VS*)(z_ - 3); V s = vec_madd(g_scale, e.q, (V){0.0f, 0.0f, 0.0f, 0.0f}); key.v = (u32)z_[0] << 16 | z_[4]; VU z = vec_splat_u32(0); mn = vec_madd(s, vec_ctf((VU)vec_mergeh((VS)z, u), 0), o.q); mx = vec_madd(s, vec_ctf((VU)vec_mergel((VS)z, u), 0), o.q); }
};
union Nu_01022dc8 { Nd_01022dc8 x; V q; }; 
static inline Nu_01022dc8 gn(const Nd_01022dc8* p) { Nu_01022dc8 r; r.x = *p; return r; }
static inline const Nd_01022dc8& idn(const Nu_01022dc8& a) { return a.x; }
struct Nz { u32 w; union { u32 cnt; u16 s[2]; }; };
struct Tr_01022dc8 { 
  static __attribute__((always_inline)) void q(Tr_01022dc8* t, const Nd_01022dc8* n, const Pr_01022dc8* p, const V4_01022dc8& e, const V4_01022dc8& o, const Bx_01022dc8& b, Ar_01022dc8<Kt_01022dc8>& out); };
void Tr_01022dc8::q(Tr_01022dc8* t, const Nd_01022dc8* nd, const Pr_01022dc8* p, const V4_01022dc8& e, const V4_01022dc8& o, const Bx_01022dc8& b, Ar_01022dc8<Kt_01022dc8>& out) {
  const Nu_01022dc8& n_ = gn(nd); const Nd_01022dc8& n = n_.x;
  if (n.leaf()) { if (n.empty()) return;
    int k = n.cnt; const Pr_01022dc8* r = p + n.w; const u16* z = &r->kh;
    for (int i = 0; i < k; i++, z += 8) { Kt_01022dc8 key; V mn, mx; Pr_01022dc8::uq(z, key, mn, mx, e, o); VU m = (VU)vec_and(vec_cmpge(mx, b.lo.q), vec_cmpge(b.hi.q, mn)); m = vec_or(g_mask.m[14], m); bool hit = vec_all_eq(m, (VU)vec_splat_s32(-1));  if (hit) out.push(key); }
  } else {
    int a = n.axis(); const Nd_01022dc8* l = (const Nd_01022dc8*)((const char*)nd + nd->off()); const Nd_01022dc8* h = l + 1;
    float oo = o(a), ee = e(a); float f = ee * (n.s[0] / 65535.0f) + oo; float g = ee * (n.s[1] / 65535.0f) + oo; if (f > b.hi(a)) q(t, l, p, e, o, b, out); else if (g < b.lo(a)) q(t, h, p, e, o, b, out); else { q(t, l, p, e, o, b, out); q(t, h, p, e, o, b, out); }
  } }
struct V4s { V4_01022dc8 e, o; }; struct Xc { V4_01022dc8 e, o; Xc(V a, V b) { o.q = a; e.q = b; } const V4_01022dc8& ge() const { return e; } const V4_01022dc8& go() const { return o; } const V4_01022dc8& operator[](int i) const { return (&e)[i]; } };
static inline V4_01022dc8 sb(const V4_01022dc8& a, const V4_01022dc8& b) { V4_01022dc8 r; r.q = vec_sub(a.q, b.q); return r; }
struct Xf { V4_01022dc8 e, o; }; struct Xg { V4_01022dc8 o, e; };
struct Tx_01022dc8 { const Nd_01022dc8* nd; int p1[6]; const Pr_01022dc8* pr; int p2[4]; V4_01022dc8 lo, hi; void query(const Bx_01022dc8& b, Ar_01022dc8<Kt_01022dc8>& out) const;  };
void Tx_01022dc8::query(const Bx_01022dc8& b, Ar_01022dc8<Kt_01022dc8>& out) const { V4_01022dc8 o(lo.q); Tr_01022dc8::q((Tr_01022dc8*)nd, nd, pr, V4_01022dc8(vec_sub(hi.q, lo.q)), o, b, out); }
// as ._ZN11Tr_01022dc81qEPS_PK11Nd_01022dc8PK11Pr_01022dc8RK11V4_01022dc8S9_RK11Bx_01022dc8R11Ar_01022dc8I11Kt_01022dc8E 01022dc8
// as ._ZNK11Tx_01022dc85queryERK11Bx_01022dc8R11Ar_01022dc8I11Kt_01022dc8E 01023df0
