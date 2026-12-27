struct C { u32 st[4]; u32 n[2]; u8 b[64]; u32 z[4]; u8 done; };
extern "C" { static __attribute__((noinline)) void fn_00ae0980(C* a0, const u8* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
extern "C" void fn_00bc8580(void*, const void*, u32);
struct C_tw : C {};
void f(C* c, const u8* p, u32 len) { if (c->done) return; C_tw* c_q = (C_tw*)c; u32 i, k = (c_q->n[0] >> 3) & 63; if ((c_q->n[0] += len << 3) < (len << 3)) c_q->n[1]++; c_q->n[1] += len >> 29; u8* b = c_q->b; u32 pl = 64 - k; if (len >= pl) { fn_00bc8580(&b[k], p, pl); fn_00ae0980(c, b); for (i = pl; i + 63 < len; i += 64) fn_00ae0980(c, &p[i]); k = 0; } else i = 0; fn_00bc8580(&b[k], &p[i], len - i); }