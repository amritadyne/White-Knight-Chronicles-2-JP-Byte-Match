#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_00bc8090(void*);
struct Root { virtual ~Root() {} virtual void k(); };
struct O { char c[76];  };
struct Fl { bool a, b; void clear() { a = 0; b = 0; }  };
struct D_008b3d6c : Root { char p[32]; u32 f36; O o[2]; char q[408]; bool f600; char r[11]; Fl f612; D_008b3d6c(); virtual void k(); };
D_008b3d6c::D_008b3d6c() {
f612.clear();
f36 = 0;
for (int i = 0; i < 2; i++) fn_00bc8090(&o[i]);
f600 = 0; }
struct D_008b3e0c : Root { char p[32]; u32 f36; O o[2]; char q[408]; bool f600; char r[11]; Fl f612; D_008b3e0c(); virtual void k(); };
D_008b3e0c::D_008b3e0c() {
f612.clear();
f36 = 0;
for (int i = 0; i < 2; i++) fn_00bc8090(&o[i]);
f600 = 0; }
