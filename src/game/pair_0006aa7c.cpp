#include "wkc2.h"
#include "wkc2_lock.h"
extern "C" void fn_01058908(int); struct S { char z[52]; int a, b; };
extern "C" int fn_0006aa7c(S* s) { if (s->b) { fn_01058908(s->b); lock_sleep(1000); } if (s->a) { fn_01058908(s->a); lock_sleep(1000); } return 0; }
