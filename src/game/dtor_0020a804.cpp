#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00c08be0(void*);
extern "C" void fn_00bf4518(void*);
extern "C" void fn_00032f00(void*);
struct H { void** p; ~H() { if (p) { fn_00032f00(*p); p = 0; } } };
struct D_0020a804 { H a; int f4; H b; ~D_0020a804(); };
D_0020a804::~D_0020a804() { fn_00c08be0(&b); fn_00bf4518(&a); f4 = 0; }
struct D_0020daa4 { H a; int f4; H b; ~D_0020daa4(); };
D_0020daa4::~D_0020daa4() { fn_00c08be0(&b); fn_00bf4518(&a); f4 = 0; }
