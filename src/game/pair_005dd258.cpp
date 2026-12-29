#include "wkc2.h"
struct R { int k0; int k4; u32 k8; R* k12; char s[32]; void reset() { k0 = -1; k4 = 0; k8 = 0; k12 = 0; __builtin_memset(s, 0, 32); } };
extern "C" static R* __attribute__((noinline)) stub_005dab70(void* p0) { R* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" int fn_00bc31f0(char*, const char*); extern "C" int fn_00036144(const char*, u32);
enum BL { F_ = 0, T_ = 1 };
extern "C" BL fn_005dd258(void* s, const char* a, const char* n, const char* c, int f, int g) { R* p = stub_005dab70(s); if (p == 0) return F_; p->k0 = 111; R* q = stub_005dab70(s); if (q == 0) { p->reset(); return F_; } p->k0 = -1; p->k4 = 0; p->k8 = 0; q->reset(); p->k12 = q; __builtin_memset(p->s, 0, 32); fn_00bc31f0(p->s, n); p->k4 = 4; p->k0 = fn_00036144(a, (u32)-1); q->k4 = 5; q->k0 = fn_00036144(c, (u32)-1); if (g < 0) { p->k8 |= 0x80000000; q->k8 |= 0x80000000; } if (f) { p->k8 |= 4641; q->k8 |= 8737; } return T_; }
