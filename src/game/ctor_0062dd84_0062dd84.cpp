#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_0062dc08(void*) { stub_any(); }
struct Root { virtual ~Root() {} virtual void k(); };
extern "C" void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30");
struct D_0062dd84 : Root { char p4[32]; u32 f36; char p40[228]; bool f268; char p269[3]; char b1[128]; u32 f400; char p404[4]; float f408; char p412[4]; float f416; u16 f420; char p422[2]; u32 f424; u16 f428; u16 f430; u32 f432; u32 f436; u8 f440; char p441[23]; u32 f464; u32 f468; char b2[1536]; char p2008[36]; char b3[128]; char b4[256]; char b5[256]; D_0062dd84(); virtual void k(); };
D_0062dd84::D_0062dd84() {
f36 = 0; f268 = 0; memset(b1, 0, 128);
f400=0;
f408=0;
f432=1;
f436=1;
stub_0062dc08(this);
f424=0;
f428=0;
f430=1;
f440=0;
memset(b3, 0, 128);
f416=0;
f420=0;
f464 &= 0x47fffff;
f468=0;
memset(b2, 0, 1536); memset(b4, 0, 256); memset(b5, 0, 256);
}
