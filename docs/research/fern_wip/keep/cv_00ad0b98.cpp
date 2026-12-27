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

struct Nm { const char* s; u32 h; }; struct V { u32 a; int b; void* c; s64 d; u32 e; }; extern V nv __asm__("lbl_0153d210");
extern "C" { u32 fn_00aceee0(const char*); void fn_00adecdc(void*); void fn_00adec30(void*); void fn_00ac7a50(char*, const char*, u32); }
struct Nm2 : Nm { void sq(const Nm& q) { s = q.s; h = q.h; } void sr(const Nm& q) { const char* a = q.s; u32 b = q.h; s = a; h = b; } void set(const char* q) { s = q; h = (u32)fn_00aceee0(q); } Nm2() { s = 0; h = (u32)fn_00aceee0(0); } }; struct V2 : V {  void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } };
struct R { int ty; int er; Nm2 nm; V2 v; s64 a, b, c, d; const char* p; u16 k; }; struct Ev; struct Md { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(Ev*); u32 z4; u32 id; u32 z[13]; Md* volatile nx; };
static inline void sn(Nm* n, const char* s) { n->s = s; n->h = (u32)fn_00aceee0(s); } static inline void sn2(Nm* n, const char* s) { u32 h = (u32)fn_00aceee0(s); n->s = s; n->h = h; } struct Op;
struct X { char s[256]; s64 a, b; }; struct Ev { u32 z0, z1; Op* o; u32 z2[6]; R* ty; u16 k; u8 z3[22]; } __attribute__((aligned(16)));
struct T { u8 z[328]; Md* md; }; struct Op { u32 z[13]; Nm nm; u32 z1; int ty; u32 z2[25]; s64 a168; s64 z3; s64 a184; }; static inline Md* asc(Md* m) { if (m->id == 0x63616368) return m; return 0; } static inline bool isc(Md* m) { return m->id == 0x63616368; } extern "C" bool fn_00ab8688(Md*, void*);

int f(T* t, Op* o) { int k0 = o->ty; if (k0 != 10) return 0; const char* q = o->nm.s; if (*q == 0) return 0; struct { char s[256]; s64 a, b; } b; fn_00ac7a50(b.s, o->nm.s, 256); b.a = o->a184; b.b = o->a168; Ev e = { 0 }; R r = { 0 }; r.v.set(&nv); e.k = 128;  e.ty = &r; r.ty = k0; for (Md* m = t->md; m != 0; m = m->nx) { if (asc(m) && fn_00ab8688(m, b.s)) return 1; Md* q = m->nx; if (q != 0) { r.ty = 16; r.p = b.s; sn(&r.nm, b.s); r.v.b = (int)q; r.a = b.a; r.c = b.b; m->v5(&e); if (r.er != 0) break; } } return 0; }
// as ._Z1f 0