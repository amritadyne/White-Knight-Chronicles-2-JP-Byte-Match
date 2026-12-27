#include "wkc2.h"
enum K { K0, K1, K2, K3 };
extern "C" K fn_00280ad0(int a, int b) { switch (a) { case 1: switch (b) { case 1: case 2: return K1; case 3: return K2; } break; case 2: switch (b) { case 1: case 2: return K1; case 3: return K2; } break; case 3: switch (b) { case 1: case 2: return K2; case 3: return K1; } break; } return K0; }
