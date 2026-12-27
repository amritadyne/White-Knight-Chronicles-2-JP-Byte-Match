// Twins of functions matched in the same units (nearest matched function).
#include "wkc2.h"
extern "C" {
void fn_01056944(void*, const char*, void*);
static int __attribute__((noinline)) stub_00a95f74(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
int fn_00a965e8(const char* fmt, ...) {
    u32 buf[66] __attribute__((aligned(8)));
    __builtin_va_list ap;
    __builtin_va_start(ap, fmt);
    fn_01056944((void*)(buf), fmt, (void*)ap);
    return stub_00a95f74((void*)(buf));
}
static int __attribute__((noinline)) stub_00aa1e24(int p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
int fn_00aa1f14(int id, const char* fmt, int n, ...) {
    u32 buf[256] __attribute__((aligned(8)));
    __builtin_va_list ap;
    __builtin_va_start(ap, n);
    fn_01056944((void*)(buf), fmt, (void*)ap);
    return stub_00aa1e24(id, (void*)(buf), n);
}
static int __attribute__((noinline)) stub_00a7f074(int p0, void* p1, void* p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
int fn_00a7f120(int id, void* p, const char* fmt, ...) {
    u32 buf[256] __attribute__((aligned(8)));
    __builtin_va_list ap;
    __builtin_va_start(ap, fmt);
    fn_01056944((void*)(buf), fmt, (void*)ap);
    return stub_00a7f074(id, p, (void*)(buf));
}
struct Sz { void* off; u32 z[3]; u32 size; };
static u32 __attribute__((noinline)) stub_00a3be08(Sz* p0, u32* p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
u32 fn_00a3bf30(Sz* a, u32* out) {
    u32 v;
    if (a && out) {
        v = 0;
        u32 r = stub_00a3be08(a, &v);
        if (r == 0) {
            if (v == 0) return 200;
            *out = (u32)((int)(a->size) + (int)(a->off));
        }
        return r;
    }
    return 2;
}
struct Vt { void* f[40]; };
extern Vt* g_0153165c_;
struct Pr { u32 a, b; };
void* fn_00a3ce74(Pr a, Pr b) { return ((void* (*)())g_0153165c_->f[22])(); }
struct Rg { u32 p, n; };
static void __attribute__((noinline)) stub_00a6e14c(void* p0, Rg* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
void fn_00a4163c(void*, void*);
void fn_00a6e1b4(void* o, u32* q) {
    Rg r;
    u32 p = *q;
    r.p = p; r.n = 28;
    stub_00a6e14c(o, &r);
    fn_00a4163c(o, (void*)(p + 28));
    fn_00a4163c(o, (void*)(p + 32));
    fn_00a4163c(o, (void*)(p + 36));
}
void* fn_00bc8580(u32, u32, u32);
struct L8 { u8 b; char p[7]; }; struct Cm { char p[16]; L8 a, b; };
void fn_00b64a38(Cm* c) {
if ((int)(FIELD(u32, (&c->a.b), 4)) != (int)(FIELD(u32, (&c->b.b), 4))) return; fn_00bc8580((u32)(FIELD(u32, (&c->b.b), 0)), (u32)(FIELD(u32, (&c->a.b), 0)), (u32)((u32)(FIELD(u32, (&c->b.b), 4)) * 48));
}
}
