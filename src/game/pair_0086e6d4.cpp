#include "wkc2.h"
extern "C" { void* fn_00bc80a0(void*, int, u32); void* fn_00bc87a0(void*, const char*); } struct GN { char p[8]; char name[128]; void set(const char* s) { fn_00bc80a0(name, 0, 128); fn_00bc87a0(name, s); } }; static GN g_0150b790; extern "C" { void fn_00bc9a90(char*); u32 fn_00bc9aa0(const char*, int*); }
struct K { const char* s; };
extern "C" void fn_0086e6d4(K* k) { if (k->s) { char b[128]; int n; fn_00bc80a0(b, 0, 128); fn_00bc87a0(b, k->s); fn_00bc9a90(b); char* p = b; char* e = 0; int c = 0; bool on = false; while (*p) { u32 ch = fn_00bc9aa0(p, &n); if (ch == 32 || ch == 0xe38080) { if (!on) { e = p; on = true; } c += n; } else { c = 0; on = false; } p += n; } if (on) fn_00bc80a0(e, 0, c); if (b[0]) g_0150b790.set(b); } }
