// Hand-written: a clamped sum passed to a member's setter (20 copies).
#include "wkc2.h"

struct Q_00415558 { char p[264]; void* m; };
struct R_00415558 { char p[8]; Q_00415558* q; };
struct T_00415558 { char p[108]; R_00415558* r; };
struct G_00415558 { char p[108]; u32 v; };
extern "C" {

extern T_00415558* g_00415558_0;

extern G_00415558 g_00415558_1;

void fn_003d8e68(void*, u32, short);

static u16 __attribute__((noinline)) stub_004154e8(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

void fn_00415558(int a, u16 b) {
    u16 x = stub_004154e8(a);
    R_00415558* r = g_00415558_0->r;
    if (!r) return;
    Q_00415558* q = r->q;
    if (!q) return;
    void* m = q->m;
    if (!m) return;
    int s = x + b;
    if (s > 65535) s = 65535;
    fn_003d8e68(m, g_00415558_1.v, s);
}

}
