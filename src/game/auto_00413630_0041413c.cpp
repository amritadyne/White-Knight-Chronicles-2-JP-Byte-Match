// Hand-written: a clamped sum passed to a member's setter (20 copies).
#include "wkc2.h"

struct Q_0041413c { char p[264]; void* m; };
struct R_0041413c { char p[8]; Q_0041413c* q; };
struct T_0041413c { char p[108]; R_0041413c* r; };
struct G_0041413c { char p[32]; u32 v; };
extern "C" {
extern T_0041413c* g_0041413c_0;
extern G_0041413c g_0041413c_1;
void fn_003d8e68(void*, u32, short);
static u16 __attribute__((noinline)) stub_004140cc(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

void fn_0041413c(int a, u16 b) {
    u16 x = stub_004140cc(a);
    R_0041413c* r = g_0041413c_0->r;
    if (!r) return;
    Q_0041413c* q = r->q;
    if (!q) return;
    void* m = q->m;
    if (!m) return;
    int s = x + b;
    if (s > 65535) s = 65535;
    fn_003d8e68(m, g_0041413c_1.v, s);
}
}
