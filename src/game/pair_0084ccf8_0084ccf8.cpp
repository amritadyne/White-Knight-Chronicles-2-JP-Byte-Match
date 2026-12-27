#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_0084c624(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } };
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } }; struct D_0084ccf8 : Cb { char p[292]; int a; char p2[4]; int c; char q[524]; V16 v; char q2[20]; u32 b : 1, bb : 31; char r[20]; float d; s16 e; D_0084ccf8(); virtual ~D_0084ccf8(); virtual void k(); };
D_0084ccf8::D_0084ccf8() { nm("\001:\371\320\001:\371\310\001:\370\250\001:\370\260\001:\370\270\001:\370\300\001:\370\310\001:\370\320\001:\370\330\001:\370\340\001:\370\350\001:\370\360\001:\370\370\001:\371");
b = 0;
a = 0;
c = 0;
v.clr();
d = 0;
e = 0;
stub_0084c624(this); }
