#include "wkc2.h"
#include <altivec.h>
#define V4 __vector float
void f(V4* p) { V4 z = (V4){0,0,0,0}; p[0] = z; p[1] = z; p[2] = z; p[3] = z; p[4] = z; p[5] = z; p[6] = z; p[7] = z; }
// as ._Z1fPU8__vectorf 00b309f0
