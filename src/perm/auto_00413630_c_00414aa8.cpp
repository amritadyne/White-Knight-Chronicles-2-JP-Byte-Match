// Hand-written: a clamped sum passed to a member's setter (20 copies).
#include "wkc2.h"

struct Q_00414aa8 { char p[264]; void* m; };
struct R_00414aa8 { char p[8]; Q_00414aa8* q; };
struct T_00414aa8 { char p[108]; R_00414aa8* r; };
struct G_00414aa8 { char p[68]; u32 v; };
extern "C" {

extern T_00414aa8* g_00414aa8_0;

extern G_00414aa8 g_00414aa8_1;

void fn_003d8e68(void*, u32, short);

static u16 __attribute__((noinline)) stub_00414a38(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

void fn_00414aa8(int a, u16 b) {
    u16 x = stub_00414a38(a);
    R_00414aa8* r = g_00414aa8_0->r;
    if (!r) return;
    Q_00414aa8* q = r->q;
    if (!q) return;
    void* m = q->m;
    if (!m) return;
    int s = x + b;
    if (s > 65535) s = 65535;
    fn_003d8e68(m, g_00414aa8_1.v, s);
}

}
