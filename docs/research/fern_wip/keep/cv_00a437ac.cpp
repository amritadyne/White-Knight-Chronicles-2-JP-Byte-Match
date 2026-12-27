#include "wkc2.h"
extern "C" int fn_00a43778(const char*);
extern "C" { extern char* g_01534704_; }
static inline int spn(const char* a, const char* b) { int n; for (n = 0; a[n]; n++) { const char* p = b; while (*p) { if (*p == a[n]) goto nx; p++; } break; nx:; } return n; }
static inline char* pbrk(char* a, const char* b) { for (; *a; a++) { const char* p = b; while (*p) { if (*p++ == *a) return a; } } return 0; }
char* f(char* s, volatile char* d_c) { const char* d = (const char*)d_c; char* zz0_ = s; if (!s) s = g_01534704_; s += spn(s, d); if (!*zz0_) { g_01534704_ = zz0_; return 0; } char* e = pbrk(zz0_, d); if (e) { *e = 0; g_01534704_ = e + 1; } else { g_01534704_ = zz0_ + fn_00a43778(zz0_); } return zz0_; }
// as ._Z1fPcPKc 00a437ac
