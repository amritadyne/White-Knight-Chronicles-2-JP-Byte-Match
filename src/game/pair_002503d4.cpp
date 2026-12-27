#include "wkc2.h"
extern int g_014dcb38;
extern "C" void fn_000bf800(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X(void* o) { self = o; } virtual ~X() { fin(); } virtual void k(); };
extern "C" void fn_00556538(void*); extern "C" void fn_00556554(void*); struct Mw { char p[116]; Mw() { fn_00556538(this); } ~Mw() { fn_00556554(this); }  };
extern "C" void fn_00032f00(void*); struct Hb { void* v; }; struct Hp { Hb* p; Hp() : p(0) {} ~Hp() { if (p) { fn_00032f00(p->v); p = 0; } } };
struct W { char g[604]; Mw m; Hp h; int z; };
extern "C" void fn_00189e48(void*); extern "C" void fn_00189e64(void*); struct M1 { char p[320]; M1() { fn_00189e48(this); } ~M1() { fn_00189e64(this); }  };
extern "C" void fn_00bc6060(void*); extern "C" void fn_00bc6050(void*); struct M2 { char p[44]; M2() { fn_00bc6060(this); } ~M2() { fn_00bc6050(this); }  };
extern "C" void fn_00237c98(void*); extern "C" void fn_002351cc(void*); struct M3 { char p[252]; M3() { fn_00237c98(this); } ~M3() { fn_002351cc(this); }  };
extern "C" void fn_002340a8(void*); extern "C" void fn_00234254(void*); struct M4 { char p[88]; M4() { fn_002340a8(this); } ~M4() { fn_00234254(this); }  };
extern "C" void fn_00272024(void*); extern "C" void fn_00271ff4(void*); struct M5 { char p[64]; M5() { fn_00272024(this); } ~M5() { fn_00271ff4(this); }  };
extern "C" void fn_00268c18(void*); extern "C" void fn_00268a2c(void*); struct M6 { char p[64]; M6() { fn_00268c18(this); } ~M6() { fn_00268a2c(this); }  };
struct D_002503d4 { X x; char g272[16]; struct Wa { struct Wb { W w[40]; } w; } w; char g29408[336]; Hp h; char g29748[28]; M1 a; M2 b; M3 c; M4 d; M5 e; M6 f; D_002503d4(); ~D_002503d4(); };
D_002503d4::~D_002503d4() { g_014dcb38 = 0; }
