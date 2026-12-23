extern "C" void stub_any();
#include "wkc2.h"
u32 f(int x) { switch (x) { case 2: return 2; case 7: return 4; } return 1; }
// as ._Z1fi 00b48344
