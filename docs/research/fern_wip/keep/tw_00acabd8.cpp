#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { __isync(); return (*p); }
static inline bool cas(volatile u32* p, u8 o, s8 n) { u8 r; do { r = __lwarx(p); if (o != r) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u8 o, u8 n) { s8 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u8 n) { do { s8 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, s8 d) { u8 o; do { o = ld(p); } while ((!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u8 f) { s8 o; do { o = ld(p); } while ((!cas(p, o, o | f))); }
extern "C" { int fn_00bc97a0(const char*, const char*) __attribute__((pure)); void* fn_00bc8580(void*, const void*, u32); }
struct Nm { const char* s; s8 h; }; struct V; extern const V nv __asm__("lbl_0153d210"); struct V { u32 a, b, c; u64 d; u32 e; bool nl() const { return eq(nv); } bool nn() const { return nv.eq(*this); } bool vv(const V& o) const { return !nl() && eq(o); } bool vw(const V& o) const { return !nn() && eq(o); } bool ov(const V& o) const { return !nl() && o.eq(*this); } bool ow(const V& o) const { return !nn() && o.eq(*this); } bool e2(const V* q) const { const V& o = *q; return o.a == a && o.b == b && o.c == c && o.d == d && o.e == e; } bool eq(const V& o) const { return o.a == a && o.b == b && o.c == c && o.d == d && o.e == e; } }; 
struct P { int ty; s8 er; Nm nm; V v; }; static inline bool operator==(const V& x, const V& o) { return o.a == x.a && o.b == x.b && x.c == o.c && x.d == o.d && o.e == x.e; }
static inline bool operator!=(const V& x, const V& o) { return !(x == o); }
static inline bool veq(V x, const V& o) { return x.a == o.a && x.b == o.b && x.c == o.c && x.d == o.d && o.e == x.e; }
struct Op { u32 z[16]; P p; s64 a112, a120, a128, a136; char* a144; u32 z3[3]; u8 a160; s64 a168; s64 a176; s64 a184; char* a192; };
struct SG { u32 z[4]; void* (*cpy)(void*, const void*, u32); }; extern SG sg __asm__("lbl_0141c5d8");
static inline void mc(void* d, const void* s, s64 n) { if (unlikely((u32)n <= 4095)) fn_00bc8580(d, s, (u32)n); else sg.cpy(d, s, (u32)n); }
static inline bool isr(const int* t) { return *t == 10 || *t == 6; }
static inline bool nmq(const Nm& a, const Nm& b) { return a.s && b.s && fn_00bc97a0(a.s, b.s) == 0; }
static inline bool same(const P* a, const P* b) { if (!nv.eq(a->v) && b->v.eq(a->v)) return true; return nmq(a->nm, b->nm); }
static inline bool samr(const P& a, const P& b) { return (!nv.eq(a.v) && b.v.eq(a.v)) || nmq(a.nm, b.nm); }
static inline bool samo(const Op* x, const Op* y) { const P* a = &x->p; const P* b = &y->p; if (!nv.eq(a->v) && b->v.eq(a->v)) return true; return nmq(a->nm, b->nm); }
static inline bool sm(const V& av, const V& bv, const Nm& an, const Nm& bn) { if (!nv.eq(av) && bv.eq(av)) return true; return an.s && bn.s && fn_00bc97a0(an.s, bn.s) == 0; }
static inline bool vq(const V& av, const V& bv) { return !nv.eq(av) && bv.eq(av); }
static inline bool isP(const P* p) { return p->ty == 10 || p->ty == 6; }
static inline bool isO(const Op* o) { return o->p.ty == 10 || 6 == o->p.ty; }
static inline bool isX(const Op* o) { const P* p = &o->p; return p->ty == 10 || p->ty == 6; }
static inline bool in1(s64 v, s64 l, s64 h) { return v >= l && v < h; }
static inline bool in2(s64 v, s64 l, s64 h) { return v > l && v < h; }
static inline bool in3(const s64& v, const s64& l, const s64& h) { return v >= l && v < h; }
static inline bool in4(const s64& v, const s64& l, const s64& h) { return v > l && v < h; }
static inline s64 mn(s64 a, s64 b) { return a < b ? a : b; }
struct P_tw : P {};
struct Op_tw : Op {};
int f(Op* a, Op* b) { if (b == a) return 0; Op_tw* b_q = (Op_tw*)b; P* p = &a->p; if (!isP(p) || a->a128 == 0) return 0; P* q = &b->p; P_tw* q_q = (P_tw*)q; if (!isP(q) || !(vq(p->v, q_q->v) || nmq(p->nm, q_q->nm))) return 0; s64 y = a->a112; s64 x = b_q->a184; s64 l = a->a128; char* s = b_q->a192; char* d = a->a144; s64 e = b_q->a168 + b_q->a184; if (y >= b_q->a184 && y < e) { s64 o = y - b_q->a184; s64 n = mn(b_q->a168 - o, l); mc(d, s + o, n); a->a128 -= n; a->a112 += n; a->a144 = n + d; a->a176 += n; } else if (in2(l + y, b_q->a184, e)) { s64 o = b_q->a184 - y; s64 n = l - o; mc(o + d, s, n); a->a128 -= n; a->a176 += n; } return 0 == a->a128; }