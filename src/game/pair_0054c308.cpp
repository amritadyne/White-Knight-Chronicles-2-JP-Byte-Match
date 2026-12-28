#include "wkc2.h"
struct M { char p[128]; void* t; }; struct S1 { char p[8]; M* m; }; struct SS { char p[108]; S1* s; }; extern "C" { extern SS* g_0054c308_0; char* fn_004a02e0(void*, u32, int); char* fn_0049ff98(void*); char* fn_004a0218(void*, u32, int); char* fn_0049ff18(void*); }
extern "C" {
extern "C" int fn_0054c308(u8* a, u32* b, u32 k) { void* t = g_0054c308_0->s->m->t; u32 i; int n; char* p = fn_004a02e0(t, k, 0); if (!(p)) { p = fn_004a0218(t, k, 0); if (!p) return 0; i = (u32)(p - fn_0049ff18(t)) / 52; n = 1; } else { n = 0; i = (u32)(p - fn_0049ff98(t)) / 52; } *a = n; *b = i; return 1; }
}
