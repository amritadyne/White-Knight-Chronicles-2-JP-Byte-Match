#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow));
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } };
struct D_00921be0 : Cb { char p[100]; bool b136, b137; int k140; int k144; char p1[8]; float k156; char p2[104]; bool b264; D_00921be0(); virtual ~D_00921be0(); virtual void k(); };
D_00921be0::D_00921be0() { nm("\001:\371\320\001:\371\310\001:\370\250\001:\370\260\001:\370\270\001:\370\300\001:\370\310\001:\370\320\001:\370\330\001:\370\340\001:\370\350\001:\370\360\001:\370\370\001:\371");
b136 = 0;
b137 = 0;
b264 = 0;
k144 = -1;
k156 = 0;
k140 = 230;
}
