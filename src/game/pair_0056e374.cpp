#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, int); struct E { char p[264]; int n; };
extern "C" {
extern "C" void fn_0056e374(E* s) { E* qs_ = s; for (s64 i = 0; i != 40; i++) { E* e = &qs_[i]; fn_00bc2f30(e, -1, 268); e->n = 0; } }
}
