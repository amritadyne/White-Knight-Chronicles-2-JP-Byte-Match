#include "wkc2.h"
struct Ct { u16 z; }; extern "C" { extern u16* g_01435078_[]; bool fn_00aa82f4(const char*, char*, u32, const char*); int fn_00aa809c(int, char*, int); int fn_00bcb570(const char*, int, int); extern const char g_01205590_[]; }
char* f(const char* s, int* o, int k, int d) { char b[32]; char* r = (char*)fn_00aa82f4(s, b, 32, g_01205590_); if (!b[0]) { if (o) *o = d; return r; } for (char* p = b; *p; p++) if (!(g_01435078_[0][*p] & 32) && *p != 45 && *p != 43 && *p != 46) { if (o) *o = fn_00aa809c(k, b, d); return r; } if (o) *o = fn_00bcb570(b, 0, 10); return r; }
// as ._Z1fPKcPiii 00aa85ec
