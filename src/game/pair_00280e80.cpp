#include "wkc2.h"
enum K { K0, K1, K2, K3 };
extern "C" K fn_00280e80(int k) { switch (k) { case 1: case 2: case 3: case 5: case 6: case 8: case 18: case 19: case 21: case 22: case 26: case 34: case 49: case 53: case 56: return K3; case 7: case 9: case 23: case 25: case 55: return K2; case 4: case 20: return K1; } return K0; }
