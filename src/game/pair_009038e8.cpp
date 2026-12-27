#include "wkc2.h"
#include "wkc2_vmath.h"

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow));
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } };
struct D_009038e8 : Cb { char p[92]; bool b128; int k132; char p1[12]; int k148; s16 h152; char p2[10]; int k164; s16 h168; D_009038e8(); virtual ~D_009038e8(); virtual void k(); };
D_009038e8::D_009038e8() { nm("\001:\371\320\001:\371\310\001:\370\250\001:\370\260\001:\370\270\001:\370\300\001:\370\310\001:\370\320\001:\370\330\001:\370\340\001:\370\350\001:\370\360\001:\370\370\001:\371");
b128 = 0;
k132 = 110;
h152 = 0;
h168 = 0;
k148 = 0;
k164 = 0;
}
