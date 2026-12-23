extern "C" void stub_any();
#include "wkc2.h"
enum En { E0, E1, E2, E3 };
En f(int x) { switch (x) { case 1: return E3; case 2: return E2; case 3: return E1; } return E0; }
// as ._Z1fi 00b6cf50
