#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc80a0(void*, int, u32); char* fn_00bc87a0(char*, const char*); }
struct D { int id; u16 a; char t[512]; char b[2][128]; D() { id = 0; a = 0; fn_00bc80a0(t, 0, 512); fn_00bc80a0(b, 0, 256); } }; struct N { char z[10296]; int st; }; struct GG { N* m; char z[12]; u32 k; }; struct S { int z; u32 a; }; extern "C" { extern GG g_0150c330; const char* fn_008f5b1c(N*, u32); u32 fn_008fd3f8(N*); u32 fn_008ffb38(N*); void fn_008f5bf4(N*); void fn_008f8be4(N*, int, u32, D, int); }
extern "C" void fn_00927684(S* s) { D d; d.id = 1; fn_00bc87a0(d.t, fn_008f5b1c(g_0150c330.m, g_0150c330.k)); N* m = g_0150c330.m; fn_00bc87a0(d.b[0], fn_008f5b1c(m, fn_008fd3f8(m))); m = g_0150c330.m; fn_00bc87a0(d.b[1], fn_008f5b1c(m, fn_008ffb38(m))); d.a = 0; fn_008f8be4(g_0150c330.m, 17, s->a, d, 0); m = g_0150c330.m; m->st = 2; fn_008f5bf4(m); }
