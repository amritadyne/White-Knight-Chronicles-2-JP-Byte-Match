#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00034bf4(void*);
extern "C" void fn_00034dc8(void*);
extern "C" u8 fn_0003511c(void*, const char*, int, int);
extern "C" void* fn_00034c08(void*);
extern "C" int fn_00034c10(void*);
extern "C" void fn_000430e4(void*);
extern "C" void fn_00041c84(void*, void*);
extern "C" void fn_00042dd8(void*, void*, s64);
extern "C" void fn_00042d9c(void*);
extern "C" void fn_00034d48(void*);
struct Fs { char p[12]; Fs() { fn_00034bf4(this); } ~Fs() { fn_00034dc8(this); } };
struct Tb { u32 a[10]; };
struct Gp { u32 a; void* b; };
extern "C" Tb g_0135b0c4; extern "C" Gp g_014fa374; extern "C" Tb g_0135f62c; extern "C" Gp g_015090f8;
struct Ps_003c79c4 { u64 p[3776/8]; Ps_003c79c4() { fn_000430e4(this); } };
struct A_003c79c4 { char p[156]; u16 f156; };
extern "C" int fn_003c79c4(A_003c79c4* t, const char* name) { Fs f; int r = -1; if (fn_0003511c(&f, name, 0, 0)) { void* d = fn_00034c08(&f); int n = fn_00034c10(&f); Tb tb = g_0135b0c4;
 g_014fa374.b = t; t->f156 = 0; Ps_003c79c4 p; fn_00041c84(&p, &tb); fn_00042dd8(&p, d, n); fn_00042d9c(&p); fn_00034d48(&f); r = 0; } return r; }
struct Ps_006b1564 { u64 p[3776/8]; Ps_006b1564() { fn_000430e4(this); } };
struct A_006b1564 { char p[528]; u16 f156; };
extern "C" int fn_006b1564(A_006b1564* t, const char* name) { Fs f; int r = -1; if (fn_0003511c(&f, name, 0, 0)) { void* d = fn_00034c08(&f); int n = fn_00034c10(&f); Tb tb = g_0135f62c;
 g_015090f8.b = t; t->f156 = 0; Ps_006b1564 p; fn_00041c84(&p, &tb); fn_00042dd8(&p, d, n); fn_00042d9c(&p); fn_00034d48(&f); r = 0; } return r; }
