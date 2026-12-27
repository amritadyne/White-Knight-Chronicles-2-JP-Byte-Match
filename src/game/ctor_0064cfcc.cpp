#include "wkc2.h"
// Stands in for the declarations of the original's headers: their number decides the order of some operands.
template <int N> struct header_decls : header_decls<N - 1> {};
template <> struct header_decls<0> {};
template struct header_decls<1>;
extern "C" void stub_any();
extern "C" void fn_00046278(void*);
extern "C" void fn_005eb5d4(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct O { char c[76]; void reset() { fn_00046278(this); } };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
struct D_0064cfcc : Root { char p4[32]; u32 f36; O o; O o2; char p192[36]; char b1[128]; u32 f356; u16 f360; char p362[2]; union { struct { u32 b0 : 1, b1a : 3, b3 : 28; }; struct { u16 h364, f366; }; }; int f368; int f372; char p376[8]; float f384; u16 f388; char p390[6]; u32 a[8]; u16 f428; char p430[2]; char g[8]; char p440[48]; u16 f488; u16 f490; bool f492; char p493[3]; u32 f496; char b2[1280]; char p1780[4]; u32 f1784; D_0064cfcc(); virtual void k(); };
D_0064cfcc::D_0064cfcc() {
memset(b1, 0, 128);
b0=0;
f36=0;
f388=0;
f492=0;
o.reset(); o2.reset();
b1a=0;
f368=1;
f372=1;
f492=0;
f384=0;
f388=0;
f360=0;
f366=0;
f496=0;
f428=0;
for (int i = 0; i < 8; ++i) { a[i] = 0; } fn_005eb5d4(g);
f488 = 0; f490 = 0; memset(b2, 0, 1280); f356 = 0; f1784 = 0;
}
struct D_0064dcc0 : Root { char p4[32]; u32 f36; O o; O o2; char p192[36]; char b1[128]; u32 f356; u16 f360; char p362[2]; union { struct { u32 b0 : 1, b1a : 3, b3 : 28; }; struct { u16 h364, f366; }; }; int f368; int f372; char p376[8]; float f384; u16 f388; char p390[6]; u32 a[8]; u16 f428; char p430[2]; char g[8]; char p440[48]; u16 f488; u16 f490; bool f492; char p493[3]; u32 f496; char b2[1280]; char p1780[4]; u32 f1784; D_0064dcc0(); virtual void k(); };
D_0064dcc0::D_0064dcc0() {
memset(b1, 0, 128);
b0=0;
f36=0;
f388=0;
f492=0;
o.reset(); o2.reset();
b1a=0;
f368=1;
f372=1;
f492=0;
f384=0;
f388=0;
f360=0;
f366=0;
f496=0;
f428=0;
for (int i = 0; i < 8; ++i) { a[i] = 0; } fn_005eb5d4(g);
f488 = 0; f490 = 0; memset(b2, 0, 1280); f356 = 0; f1784 = 0;
}
