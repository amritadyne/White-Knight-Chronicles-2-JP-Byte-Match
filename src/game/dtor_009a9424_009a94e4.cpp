#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bcd400(void*);
extern "C" void fn_009a52d8(void*);
extern "C" void __attribute__((noinline)) stub_009a8f74(void* p) { stub_any(); }
struct Eb { int a[4]; void rel() { fn_009a52d8(this); } ~Eb() { rel(); } };
struct E : Eb {  };
struct M { int a; ~M() { fn_00bcd400(this); } };
struct Arr { E e[256];  };
struct D_009a94e4 : Arr { char q[16]; M m; ~D_009a94e4(); };
D_009a94e4::~D_009a94e4() { stub_009a8f74(this); }
