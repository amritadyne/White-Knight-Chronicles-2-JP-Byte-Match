// flags: -O2
#include "wkc2.h"
extern "C" { extern const u16* g_01435078_[]; int fn_00bcb570(const char*, char**, int); int fn_00aa809c(char**, const char*, int); extern const char g_01205590_[]; }
static u32 __attribute__((noinline)) stub_00aa82f4(const char*, char*, int, const char*) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static inline int num(const char* b) { for (; *b; b++) { u8 c = *b; if (!(g_01435078_[0][c] & 32) && c != 45 && c != 43 && c != 46) return 0; } return 1; }
static inline int num2(const char* b) { while (*b) { if (!(g_01435078_[0][(int)*b] & 32) && *b != 45 && *b != 43 && *b != 46) return 0; b++; } return 1; }
static inline int val(char** t, const char* b, int d) { if (num2(b)) return fn_00bcb570(b, 0, 10); return fn_00aa809c(t, b, d); }
u32 f(const char* s, int* o, char** t, int d) { char b[32]; u32 r = stub_00aa82f4(s, b, 32, g_01205590_); if (b[0]) { if (num(b)) { if (o) *o = fn_00bcb570(b, 0, 10); } else if (o) *o = fn_00aa809c(t, b, d); } else if (o) *o = d; return r; }
// as ._Z1fPKcPiPPci 00aa85ec
