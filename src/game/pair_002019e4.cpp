#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00032f00(void*);
extern "C" void __attribute__((noinline)) stub_002016f8(void*) { stub_any(); }
struct hd1; struct hd2; struct hd3;
struct Hb { void** p; void rel() { if (p) { fn_00032f00(*p); p = 0; } } ~Hb() { rel(); } };
struct H : Hb {  };
struct Bz { char p[92]; virtual ~Bz() __asm__("fn_00032ff0"); virtual void k(); };
struct Ar { H h[16]; ~Ar() {} };
struct Br : Bz { Ar h;  };
struct D_002019e4 : Bz { Ar h; virtual ~D_002019e4(); virtual void k(); };
D_002019e4::~D_002019e4() { stub_002016f8(this); }
