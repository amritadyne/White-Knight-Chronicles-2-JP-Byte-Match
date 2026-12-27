#include "wkc2.h"
extern "C" void stub_any();
extern "C" void __attribute__((noinline)) stub_004da730(void*) { __asm__(""); }
extern "C" void __attribute__((noinline)) stub_004db1c4(void*) { stub_any(); }
#include "wkc2_ref.h"
struct RD { RefBlock<2>* p; ~RD() { ((Ref<2>*)this)->free(); } };
struct S_004dc4f8 { RD a; char p[140]; S_004dc4f8() { stub_004da730(this); } };
struct D_004dc4f8 { char p[64]; S_004dc4f8 a; struct Q { char r[36]; S_004dc4f8 b; Q() {} } q; D_004dc4f8(); };
D_004dc4f8::D_004dc4f8() { stub_004db1c4(this); }
