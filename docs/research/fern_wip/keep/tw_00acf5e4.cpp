#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();
struct T; struct Op; extern "C" void fn_00aca484(Op*, void*);
struct At { s64 dl; u64 b; u32 c; u32 fl; u64 d; u64 e; void set(const At* a) { *this = *a; } void sr(const At& a) { *this = a; } At& eq(const At* a) { dl = a->dl; b = a->b; c = a->c; fl = a->fl; d = a->d; e = a->e; return *this; } };
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct Op { Op* nx; u32 z; At at; u32 z1[3]; u32 seq; u8 z2[92]; T* t; u8 z3[72]; Op(int) { fn_00aca484(this, this + 1); } };
struct T { u8 z[364]; volatile u32 run; u8 z1[152]; Op* volatile fr; u8 z2[20]; volatile u32 n; u8 z3[8]; volatile u32 mx; };
struct SG { u32 z[2]; Al* al; u16 mx; }; extern SG sg __asm__("lbl_0141c5d8");
struct G2 { T* t; volatile u32 seq; }; G2 g __asm__("lbl_0153d244");
extern "C" { bool fn_00c5f334(T*); void fn_00aca3e8(Op*); void fn_00aca484(Op*, void*); void fn_00adea8c(const char*, ...);
static __attribute__((noinline)) Al* fn_00acf1b0(T* a) { Al* r; __asm__("" : "=r"(r) : "r"(a)); stub_any(); return r; } }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
typedef Op* volatile VP;
static inline Op* lp(VP* p) { Op* o = *p; __asm__ volatile("isync" : : : "memory"); return o; }
static inline Op* q1(VP* p, Op* o, Op* n) { return (Op*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline Op* q2(VP* p, Op* o, Op* n) { return (Op*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q3(VP* p, Op* o, Op* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q4(Op* o, VP* p) { return cas((volatile u32*)p, (u32)o, 0); }
static inline Op* q5(VP* p, Op* o, Op* n) { do { Op* r = (Op*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
static inline Op* q6(VP* p, Op* o, Op* n) { Op* r; do { r = (Op*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
static inline u32 fadd(volatile u32* p, u32 d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); return o; }
static inline u32 fad2(volatile u32* p, u32 d) { u32 o; do { o = ld(p); } while (!cas(p, o, o + d)); return o; }
static inline u32 inc(volatile u32* p) { add(p, 1); return ld(p); }
static inline Op* pop(VP* p) { Op* o; do { o = (Op*)ld((volatile u32*)p); if (o == 0) return 0; } while (unlikely(!q3(p, o, o->nx))); o->nx = 0; return o; }
static inline void mxs(volatile u32* p, u32 v) { u32 c = ld(p); while (v > c) { if (cas(p, c, v)) break; c = ld(p); } }
struct At_tw : At {};
struct T_tw : T {};
Op* f(T* t, At* at) { T_tw* t_q = (T_tw*)t; At_tw* at_q = (At_tw*)at; if (unlikely(!fn_00c5f334(t_q)) || unlikely(ld(&t->run) == 0)) return 0; bool pr = false; if (at) { u32 fl = at->fl; pr = (fl & 0x800) != 0; if (unlikely((fl & 0xffffc700) != 0)) fn_00adea8c("Invalid fios::opattr_t.opflags: 0x%08X     Valid mask: 0x%08X\n", (int)fl, 14591); }
Op* o; if (unlikely(pr)) { al: void* q = fn_00acf1b0(t)->v0(sg.mx + 232, 0x10400303, 0, 0); o = likely(q != 0) ? new (q) Op(1) : 0; if (unlikely(o == 0)) return 0; pr = true; } else { o = pop(&t->fr); if (o == 0) goto al; }
fn_00aca3e8(o); o->t = t_q; if (at) o->at.set(at); o->seq = fadd(&g.seq, 1); o->at.fl &= ~0x800; if (unlikely(pr)) o->at.fl |= 0x800; volatile u32* q = &t->n; add(q, 1); mxs(&t->mx, ld(q)); return o; }
