#include "wkc2.h"
struct S { int z[2]; void* p; }; extern "C" int fn_007e7690(void*); 
extern "C" int fn_007e3080(S* s) { switch (fn_007e7690(s->p)) { case 1: return 2; case 2: return 6; case 4: return 1; case 8: return 5; case 16: return 3; case 32: return 7; case 128: return 4; } return 0; }
