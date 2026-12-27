#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_00677950(void* p) { stub_any(); }
extern "C" void* fn_00bc80a0(void*, int, u32); extern "C" int fn_00bc2f30(void*, int, u32); extern "C" int fn_00046278(void*);
struct Bz { virtual ~Bz() {} virtual int k(); };
struct V16 { u32 a[15]; u16 n; V16() { clr(); } int clr() { __builtin_memset(this, 0, 64); } };
struct D_0067a0a8 : Bz { u8 n[32]; long f36; char m[76]; V16 v; int f180, f184; s16 f188, f190; float f192, f196, f200; int f204; u32 b : 1, k0 : 31; D_0067a0a8(); };
D_0067a0a8::D_0067a0a8() { f36 = 0; stub_00677950(this); b = 0; f180 = 0; f184 = 0; v.clr(); f188 = 0; f190 = 0; f192 = 0; f196 = 0; f200 = 0; f204 = 0; fn_00046278(m);}
