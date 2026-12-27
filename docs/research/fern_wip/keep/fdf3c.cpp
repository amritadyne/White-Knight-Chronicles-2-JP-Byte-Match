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
struct Op; struct T; struct Nx { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Op*); };
struct Nm { const char* s; u32 h; }; struct C1 { u32 z[12]; Nm nm; }; struct C2 { u32 z[2]; u32 b; u32 z1[7]; Nm nm; };
struct X { char s[256]; s64 a, b; };
struct T_tw; struct Md { u32 ty; u32 er; const char* s; u32 z; T* a; void* id; void* c; u32 z1; s64 d32; s64 z2; s64 d48; s64 z3; s64 d64; s64 z4; X* x; };
struct T { virtual void v0(); virtual void v1(); virtual void v2(Op*); u32 z[15]; Nx* n; }; struct Op { u32 z[9]; Md* m; u16 fl; };
extern "C" { static __attribute__((noinline)) void fn_00acb11c(T* a0, Op* a1, void* a2, void* a3, const char* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); }
static __attribute__((noinline)) void fn_00acbf3c(T* a0, Op* a1, void* a2, void* a3, const char* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); }
static __attribute__((noinline)) void fn_00acc2d0(T* a0, Op* a1, void* a2, void* a3, const char* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); }
static __attribute__((noinline)) void fn_00accd44(T* a0, Op* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); }
static __attribute__((noinline)) bool fn_00acc4f8(T* a0, Op* a1, int a2, const char* a3, s64* a4, s64* a5, void** a6, void** a7) { u32 r; __asm__ volatile("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4), "r"(a5), "r"(a6), "r"(a7) : "memory"); stub_any(); return r; }
void fn_00ab6ca0(void*, u32, int); void fn_00ac7a50(char*, const char*, u32); }
struct Nn { const char* s; u32 z; }; static inline void cpy(char* b, const Nn* n) { fn_00ac7a50(b, n->s, 256); }
struct Md_tw : Md {}; struct Op_tw : Op {}; struct T_tw : T {};
static inline bool isa(const Md* m, const void* t) { return m->a == t; }
static inline bool isb(const T* t, const Md* m) { return t == m->a; }
static inline bool own(T* t, Md* m) { return m->ty == 16 && m->a == 0 && m->id == (void*)t; }
static inline bool mine(T* t, Md* m) { return m->a == 0 && m->id == (void*)t; }
static inline void dn(T* t, Op* o) { Md* m = o->m; if (unlikely(m->ty == 16) && !unlikely(m->a != 0) && m->id == (void*)t) { m->er = 0; } else { if (likely(t->n != 0)) t->n->v5(o); } }
static inline const char* gn(const Nm& n) { u32 s = (u32)n.s; u32 r = 0; if (*(const u8*)s != 0) r = s; return (const char*)r; }
void f(T* t, Op* o) { T_tw* t1 = (T_tw*)t;  if (o->fl & 1) { t->v2(o); return; } void* q = 0; void* p = 0; Md* m = o->m; if ((T_tw*)t == (T_tw*)m->a) { if (m->d32 == 0) { q = m->id; C1* c = (C1*)m->c; fn_00acb11c(t, o, q, c, gn(c->nm)); } else { C2* c = (C2*)m->c; p = m->id; fn_00acbf3c(t, o, p, &c->b, gn(c->nm)); if (m->ty == 13 && m->er == 0) fn_00ab6ca0(c, 0x100e0100, 3); } } else { switch (m->ty) { case 8: case 9: case 10: case 11: case 14: case 15: case 17: case 18: case 19: { Nn* n = (Nn*)&m->s; if (n->s) { X b; fn_00ac7a50(b.s, n->s, 256); b.a = m->d48; b.b = m->d64; if (fn_00acc4f8(t, o, 1, b.s, &b.a, &b.b, &p, &q)) fn_00acc2d0(t, o, q, p, b.s); else fn_00acc2d0(t, o, 0, 0, n->s); } else fn_00acc2d0(t, o, 0, 0, 0); } break; case 5: fn_00accd44(t, o); break; case 16: { X* x = m->x; if (m->a == 0 && m->id == (void*)t) { m->er = 0; break; } bool r = fn_00acc4f8(t, o, 1, x->s, &x->a, &x->b, &p, &q); m->er = r ? 0 : 0x80010705; fn_00acc2d0(t, o, q, p, x->s); } break; default: dn(t, o); } Md_tw* w2 = (Md_tw*)m; if (w2->er == 0x80010701) w2->er = 0; } }
