#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_008897e0(void* a) { g_any++; }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } };
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } }; struct D_00889d18 : Cb { char p[168]; V16 v; char q[4]; u32 b : 1, c : 31; char r[320]; int d; int e; char s[32]; int f; D_00889d18(); virtual ~D_00889d18(); virtual void k(); };
D_00889d18::D_00889d18() { nm("\001:\371\320\001:\371\310\001:\370\250\001:\370\260\001:\370\270\001:\370\300\001:\370\310\001:\370\320\001:\370\330\001:\370\340\001:\370\350\001:\370\360\001:\370\370\001:\371");
b = 0;
e = 0;
f = 0;
d = 0;
v.clr();
stub_008897e0(this); }
